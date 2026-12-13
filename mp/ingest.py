"""Asset ingestion: hash, copy into media/originals (read-only), store ffprobe metadata.
Source files are never modified."""
import hashlib, shutil, os, stat, json, time
from pathlib import Path
from . import db, tools
from .config import ORIGINALS

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def ingest(src, asset_id, label="", kind="video", job_id=None):
    agent = "A10_ingest_wrangler"
    tid = db.task_start(job_id, agent, f"Ingest {asset_id}")
    src = Path(src)
    digest = sha256(src)
    ORIGINALS.mkdir(parents=True, exist_ok=True)
    dst = ORIGINALS / f"{asset_id}{src.suffix.lower()}"
    if dst.exists():
        if sha256(dst) != digest:
            raise RuntimeError(f"{dst} exists with different content; refusing to overwrite")
    else:
        shutil.copy2(src, dst)
        os.chmod(dst, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    meta = tools.ffprobe(dst, job_id, agent)
    v = next((s for s in meta["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in meta["streams"] if s["codec_type"] == "audio"), None)
    summary = {
        "duration": float(meta["format"]["duration"]),
        "width": v and v["width"], "height": v and v["height"],
        "fps": v and v["r_frame_rate"], "vcodec": v and v["codec_name"],
        "acodec": a and a["codec_name"], "sample_rate": a and int(a["sample_rate"]),
        "channels": a and a["channels"], "bit_rate": int(meta["format"].get("bit_rate", 0)),
    }
    with db.conn() as c:
        c.execute("INSERT OR REPLACE INTO assets VALUES(?,?,?,?,?,?,?,?)",
                  (asset_id, kind, label, str(src), str(dst), digest, json.dumps(summary), time.time()))
    db.task_finish(tid, "done", {"stored": str(dst), "sha256": digest, **summary})
    return {"id": asset_id, "path": str(dst), "sha256": digest, **summary}

def get(asset_id):
    with db.conn() as c:
        r = c.execute("SELECT * FROM assets WHERE id=?", (asset_id,)).fetchone()
    if not r:
        raise KeyError(asset_id)
    d = dict(r); d["meta"] = json.loads(d["meta"]); return d
