"""Non-destructive timeline renderer. A timeline is JSON; sources are only read.
Stages: per-clip conform (trim, reframe, push-in, speed, freeze, grade) -> assembly
(cuts / dissolves / white flash) -> finishing (graphics, karaoke captions, mixed audio,
loudness normalisation) -> H.264/AAC MP4."""
import json, re
from pathlib import Path
from . import db, tools, ingest, graphics, captions, audio
from .config import W, H, FPS

def _conform_clip(c, src, out, job_id):
    import hashlib
    key = hashlib.sha1((json.dumps(c, sort_keys=True) + src).encode()).hexdigest()[:12]
    stamp = Path(str(out) + ".key")
    if Path(out).exists() and stamp.exists() and stamp.read_text() == key:
        return float(tools.ffprobe(out, job_id)["format"]["duration"])
    vf = []
    if c.get("reframe"):
        x, y, w, h = c["reframe"]; vf.append(f"crop={w}:{h}:{x}:{y}")
    vf.append(f"scale={W}:{H}:flags=lanczos")
    push = c.get("push", 0.0)
    if push:
        d = (c["out"] - c["in"])
        vf.append(f"scale=w='trunc({W}*(1+{push}*t/{d})/2)*2':h=-2:eval=frame:flags=bicubic,crop={W}:{H}")
    sp = c.get("speed", 1.0)
    if sp != 1.0: vf.append(f"setpts=PTS/{sp}")
    vf.append(f"fps={FPS}")
    if c.get("freeze_tail"): vf.append(f"tpad=stop_mode=clone:stop_duration={c['freeze_tail']}")
    g = c.get("grade", {})
    vf.append(f"eq=contrast={g.get('contrast',1.04)}:saturation={g.get('saturation',1.08)}:gamma={g.get('gamma',1.0)}")
    if g.get("exposure"):  # multiplicative darken for end cards
        e = g["exposure"]; vf.append(f"colorlevels=romax={e}:gomax={e}:bomax={e}")
    vf.append("unsharp=5:5:0.6:5:5:0.0")
    vf.append("format=yuv420p")
    tools.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(c["in"]), "-to", str(c["out"]),
               "-i", src, "-an", "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "medium", "-crf", "16",
               "-r", str(FPS), str(out)], job_id, "A18_vertical_format_specialist")
    p = tools.ffprobe(out, job_id)
    stamp.write_text(key)
    return float(p["format"]["duration"])

def render(timeline_path, job_id=None):
    tl = json.loads(Path(timeline_path).read_text())
    job_id = job_id or tl["id"]
    work = Path(timeline_path).parent / "work"; work.mkdir(exist_ok=True)
    out_dir = Path(timeline_path).parent
    db.job_upsert(job_id, "render", "running", tl)

    # 1. conform clips
    tid = db.task_start(job_id, "A16_lead_video_editor", f"Conform {len(tl['clips'])} clips")
    durs = []
    for i, c in enumerate(tl["clips"]):
        src = ingest.get(c["asset"])["stored_path"]
        durs.append(_conform_clip(c, src, work / f"clip_{i:02d}.mp4", job_id))
    db.task_finish(tid, "done", {"durations": durs})

    # 2. assemble with transitions; compute where each clip starts on the output timeline
    tid = db.task_start(job_id, "A17_pacing_editor", "Assemble timeline with transitions")
    inputs, fc, starts = [], [], []
    for i in range(len(durs)): inputs += ["-i", str(work / f"clip_{i:02d}.mp4")]
    for i in range(len(durs)):
        fc.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[n{i}]")
    acc, acc_len = "[n0]", durs[0]; starts.append(0.0)
    for i in range(1, len(durs)):
        tr = tl["clips"][i].get("transition_in", {"type": "cut"})
        lab = f"[a{i}]"
        if tr["type"] == "cut":
            fc.append(f"{acc}[n{i}]concat=n=2:v=1:a=0,fps={FPS}{lab}"); starts.append(acc_len); acc_len += durs[i]
        else:
            d = tr.get("duration", 0.2); kind = {"dissolve": "fade", "flash": "fadewhite"}.get(tr["type"], tr["type"])
            off = acc_len - d
            fc.append(f"{acc}[n{i}]xfade=transition={kind}:duration={d}:offset={off:.4f},fps={FPS}{lab}")
            starts.append(off); acc_len = off + durs[i]
        acc = lab
    assembled = work / "assembled.mp4"
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs]
    if fc: args += ["-filter_complex", ";".join(fc), "-map", acc]
    args += ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(assembled)]
    tools.run(args, job_id, "A17_pacing_editor")
    total = acc_len
    clip_start = {c["id"]: s for c, s in zip(tl["clips"], starts)}
    db.task_finish(tid, "done", {"duration": round(total, 3), "clip_starts": clip_start})

    def at(ref):  # resolve {"clip": id, "offset": s} or absolute float/"end-N"
        if isinstance(ref, dict): return clip_start[ref["clip"]] + ref.get("offset", 0)
        if isinstance(ref, str) and ref.startswith("end"): return total + float(ref[3:] or 0)
        return float(ref)

    # 3. graphics
    tid = db.task_start(job_id, "A20_motion_graphics_designer", "Render graphics overlays")
    ovs = []
    for j, o in enumerate(tl.get("overlays", [])):
        png = work / f"ov_{j}.png"
        if o["type"] == "headline_pill": graphics.headline_pill(o["text"], png)
        elif o["type"] == "live_badge": graphics.live_badge(png)
        elif o["type"] == "title_card": graphics.title_card(o["title"], o.get("sub", []), png)
        ovs.append((png, at(o["start"]), at(o["end"]), o.get("fade", 0.2)))
    db.task_finish(tid, "done", {"overlays": len(ovs)})

    # 4. captions
    tid = db.task_start(job_id, "A21_caption_specialist", "Build karaoke captions")
    chunks = [{"start": at(c["start"]), "end": at(c["end"]), "text": c["text"]} for c in tl.get("captions", [])]
    ass = captions.build_ass(chunks, work / "captions.ass")
    db.task_finish(tid, "done", {"chunks": len(chunks)})

    # 5. audio
    tid = db.task_start(job_id, "A25_sound_design_engineer", "Synthesize bed + SFX")
    a = tl.get("audio", {})
    bed = audio.build_bed(total, bpm=a.get("bpm", 128),
                          drop_at=at(a["drop_at"]) if a.get("drop_at") is not None else None,
                          end_hit_at=at(a["end_hit_at"]) if a.get("end_hit_at") is not None else None,
                          whooshes=[at(w) for w in a.get("whooshes", [])], out=str(work / "bed.wav"))
    db.task_finish(tid, "done", {"bed": bed})

    # 6. finishing pass
    tid = db.task_start(job_id, "A16_lead_video_editor", "Finish: overlays, captions, mix, loudness")
    target = a.get("target_lufs", -14)
    p = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", bed, "-af",
                   f"loudnorm=I={target}:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"], job_id, "A25_sound_design_engineer")
    m = json.loads(re.search(r"\{[^{}]*\}", p.stderr.split("Parsed_loudnorm")[-1], re.S).group(0))
    an = (f"loudnorm=I={target}:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(assembled), "-i", bed]
    for png, s, e, f in ovs: args += ["-loop", "1", "-t", f"{e:.3f}", "-i", str(png)]
    fc, cur = [], "[0:v]"
    for k, (png, s, e, f) in enumerate(ovs):
        idx = k + 2
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={s:.3f}:d={f}:alpha=1,fade=t=out:st={max(s, e - f):.3f}:d={f}:alpha=1[o{k}]")
        fc.append(f"{cur}[o{k}]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'[v{k}]"); cur = f"[v{k}]"
    fc.append(f"{cur}ass={ass}[vout]")
    fc.append(f"[1:a]{an},aresample=48000,alimiter=limit=0.79:attack=2:release=60:level=false,atrim=0:{total:.3f}[aout]")
    final = out_dir / f"{tl['id']}.mp4"
    args += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.3f}", str(final)]
    tools.run(args, job_id, "A16_lead_video_editor")
    db.task_finish(tid, "done", {"output": str(final)})

    resolved = {"id": tl["id"], "duration": round(total, 3), "clip_starts": clip_start,
                "captions": chunks, "overlays": [{"png": str(p), "start": s, "end": e} for p, s, e, f in ovs]}
    (out_dir / "timeline.resolved.json").write_text(json.dumps(resolved, indent=1))
    db.job_upsert(job_id, "render", "rendered", result={"output": str(final), "duration": total})
    return str(final), resolved
