"""Every external tool call goes through run() so it is logged with real exit codes."""
import subprocess, time, json, shlex
from . import db

def run(args, job_id=None, agent_id=None, check=True, capture=True):
    t0 = time.time()
    p = subprocess.run(args, capture_output=capture, text=True)
    dt = time.time() - t0
    tail = (p.stderr or "")[-1500:]
    with db.conn() as c:
        c.execute("INSERT INTO tool_runs(ts,job_id,agent_id,tool,args,exit_code,seconds,stderr_tail) VALUES(?,?,?,?,?,?,?,?)",
                  (t0, job_id, agent_id, args[0], json.dumps(args[1:])[:4000], p.returncode, dt, tail))
    if check and p.returncode != 0:
        raise RuntimeError(f"{args[0]} failed ({p.returncode}): {tail}")
    return p

def ffprobe(path, job_id=None, agent_id=None):
    p = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
            job_id, agent_id)
    return json.loads(p.stdout)
