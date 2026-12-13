"""Technical QA on an exported file. Every check is measured, not assumed."""
import json, re
from pathlib import Path
from . import db, tools, ingest
from .config import W, H

def check(path, expect_duration=None, sources=(), job_id=None, target_lufs=-14):
    agent = "A26_technical_qa_inspector"
    tid = db.task_start(job_id, agent, f"QA {Path(path).name}")
    res = []
    def add(name, ok, value, expected):
        res.append({"check": name, "pass": bool(ok), "value": value, "expected": expected})
    p = tools.ffprobe(path, job_id, agent)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    add("resolution", (v["width"], v["height"]) == (W, H), f"{v['width']}x{v['height']}", f"{W}x{H}")
    add("video codec", v["codec_name"] == "h264", v["codec_name"], "h264")
    add("pixel format", v["pix_fmt"] == "yuv420p", v["pix_fmt"], "yuv420p")
    add("frame rate", v["r_frame_rate"] == "30/1", v["r_frame_rate"], "30/1")
    add("audio present", a is not None, a and a["codec_name"], "aac")
    vd, ad = float(v.get("duration", 0)), float(a.get("duration", 0)) if a else 0
    add("A/V duration match", abs(vd - ad) < 0.1, round(vd - ad, 3), "|diff| < 0.1 s")
    if expect_duration: add("duration", abs(vd - expect_duration) < 0.15, round(vd, 3), round(expect_duration, 3))
    r = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-vf",
                   "blackdetect=d=0.25:pix_th=0.08", "-f", "null", "-"], job_id, agent)
    s = r.stderr.split("Summary:")[-1]
    I = float(re.search(r"I:\s+(-?[\d.]+)", s).group(1)); TP = float(re.search(r"Peak:\s+(-?[\d.]+)", s).group(1))
    add("integrated loudness", abs(I - target_lufs) <= 1.0, I, f"{target_lufs} ±1 LUFS")
    add("true peak", TP <= -1.0, TP, "<= -1.0 dBTP")
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)
    add("no unintended black frames", not blacks, blacks, "none >= 0.25 s")
    d = tools.run(["ffmpeg", "-hide_banner", "-nostats", "-v", "error", "-i", str(path), "-f", "null", "-"], job_id, agent, check=False)
    add("decodes without errors", d.returncode == 0 and not d.stderr.strip(), d.stderr.strip()[:200] or "clean", "clean decode")
    for sid in sources:
        x = ingest.get(sid); add(f"source untouched: {sid}", ingest.sha256(x["stored_path"]) == x["sha256"], "sha256 match", "unchanged")
    report = {"file": str(path), "passed": all(c["pass"] for c in res), "checks": res}
    db.task_finish(tid, "done" if report["passed"] else "failed", {"passed": report["passed"]})
    return report
