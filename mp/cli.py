"""python -m mp.cli <command> ...
  ingest <path> <asset_id> [label]   copy-on-ingest + metadata
  analyze <asset_id>                 scene/loudness/picture analysis + contact sheets
  render <timeline.json>             render a timeline to MP4
  qa <file.mp4> [asset_id ...]       technical QA report
  events [job_id]                    print the production event log"""
import sys, json
from pathlib import Path
from . import ingest, analyze, render, qa, db
from .config import ROOT

def main(a):
    if not a: print(__doc__); return
    cmd = a[0]
    if cmd == "ingest": print(json.dumps(ingest.ingest(a[1], a[2], a[3] if len(a) > 3 else ""), indent=1))
    elif cmd == "analyze":
        x = ingest.get(a[1]); r = analyze.analyze(x["stored_path"], ROOT / "references" / "analysis" / a[1])
        print(json.dumps({k: v for k, v in r.items() if k != "picture"}, indent=1)[:3000])
    elif cmd == "render": print(render.render(a[1])[0])
    elif cmd == "qa":
        r = qa.check(a[1], sources=a[2:]); print(json.dumps(r, indent=1))
    elif cmd == "events":
        with db.conn() as c:
            q = "SELECT ts,job_id,agent_id,type,message FROM events" + (" WHERE job_id=?" if len(a) > 1 else "") + " ORDER BY id"
            for r in c.execute(q, a[1:2]): print(dict(r))
    else: print(__doc__)

if __name__ == "__main__": main(sys.argv[1:])
