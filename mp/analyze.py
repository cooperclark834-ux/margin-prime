"""Footage analysis with real tools: scene cuts (ffmpeg scdet), loudness (EBU R128),
silence, picture stats, contact sheets. Writes JSON next to the asset analysis folder."""
import re, json
from pathlib import Path
from . import db, tools
from .config import FONT_UI

def scenes(path, threshold=8.0, job_id=None):
    p = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-an", "-vf",
                   f"scdet=threshold={threshold}:sc_pass=1,metadata=print:file=-", "-f", "null", "-"],
                  job_id, "A11_scene_scout")
    cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", p.stdout)]
    scores = [float(x) for x in re.findall(r"lavfi\.scd\.score=([\d.]+)", p.stdout)]
    return [{"t": round(t, 3), "score": round(s, 1)} for t, s in zip(cuts, scores)]

def loudness(path, job_id=None):
    p = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af",
                   "ebur128=peak=true", "-f", "null", "-"], job_id, "A25_sound_design_engineer")
    s = p.stderr.split("Summary:")[-1]
    num = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", s).group(1))
    return {"integrated_lufs": num("I"), "lra_lu": num("LRA"), "true_peak_dbfs": num("Peak")}

def silences(path, noise_db=-35, min_d=0.3, job_id=None):
    p = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af",
                   f"silencedetect=n={noise_db}dB:d={min_d}", "-f", "null", "-"], job_id, "A25_sound_design_engineer")
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", p.stderr)]
    return [{"start": a, "end": b} for a, b in zip(st, en + [None] * (len(st) - len(en)))]

def picture_stats(path, fps=2, job_id=None):
    p = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-an", "-vf",
                   f"fps={fps},scale=270:-2,signalstats,metadata=print:file=-", "-f", "null", "-"],
                  job_id, "A13_visual_intelligence")
    Y = [float(x) for x in re.findall(r"YAVG=([\d.]+)", p.stdout)]
    S = [float(x) for x in re.findall(r"SATAVG=([\d.]+)", p.stdout)]
    return {"samples": len(Y), "luma_avg": round(sum(Y) / len(Y), 1), "sat_avg": round(sum(S) / len(S), 1),
            "luma_series": [round(y) for y in Y]}

def contact_sheets(path, out_dir, every=1.0, cols=6, rows=2, job_id=None):
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    tools.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path), "-vf",
               f"fps=1/{every},scale=300:-2,drawtext=fontfile={FONT_UI}:text='%{{pts\\:hms}}':x=6:y=6:"
               f"fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7,tile={cols}x{rows}:padding=4",
               str(out_dir / "sheet_%02d.png")], job_id, "A13_visual_intelligence")
    return sorted(str(p) for p in out_dir.glob("sheet_*.png"))

def analyze(asset_path, out_dir, job_id=None):
    tid = db.task_start(job_id, "A13_visual_intelligence", f"Analyze {Path(asset_path).name}")
    res = {"scenes": scenes(asset_path, job_id=job_id), "loudness": loudness(asset_path, job_id),
           "silences": silences(asset_path, job_id=job_id), "picture": picture_stats(asset_path, job_id=job_id),
           "contact_sheets": contact_sheets(asset_path, Path(out_dir) / "sheets", job_id=job_id)}
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    (Path(out_dir) / "analysis.json").write_text(json.dumps(res, indent=1))
    db.task_finish(tid, "done", {"cuts": len(res["scenes"]), "lufs": res["loudness"]["integrated_lufs"]})
    return res
