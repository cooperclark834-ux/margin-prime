"""SQLite store: assets, jobs, tasks (agent assignments), events, tool runs."""
import sqlite3, json, time
from .config import DB_PATH, DATA

SCHEMA = """
CREATE TABLE IF NOT EXISTS assets(id TEXT PRIMARY KEY, kind TEXT, label TEXT, source_path TEXT,
  stored_path TEXT, sha256 TEXT, meta TEXT, created REAL);
CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, kind TEXT, status TEXT, spec TEXT, result TEXT,
  created REAL, updated REAL);
CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT, agent_id TEXT,
  title TEXT, status TEXT, output TEXT, started REAL, finished REAL);
CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL, job_id TEXT,
  agent_id TEXT, type TEXT, message TEXT, data TEXT);
CREATE TABLE IF NOT EXISTS tool_runs(id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL, job_id TEXT,
  agent_id TEXT, tool TEXT, args TEXT, exit_code INTEGER, seconds REAL, stderr_tail TEXT);
"""

def conn():
    DATA.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    c.executescript(SCHEMA)
    return c

def event(job_id, agent_id, type_, message, data=None):
    with conn() as c:
        c.execute("INSERT INTO events(ts,job_id,agent_id,type,message,data) VALUES(?,?,?,?,?,?)",
                  (time.time(), job_id, agent_id, type_, message, json.dumps(data or {})))

def task_start(job_id, agent_id, title):
    with conn() as c:
        cur = c.execute("INSERT INTO tasks(job_id,agent_id,title,status,started) VALUES(?,?,?,?,?)",
                        (job_id, agent_id, title, "running", time.time()))
        tid = cur.lastrowid
    event(job_id, agent_id, "task.started", title, {"task_id": tid})
    return tid

def task_finish(tid, status, output=None):
    with conn() as c:
        c.execute("UPDATE tasks SET status=?, output=?, finished=? WHERE id=?",
                  (status, json.dumps(output or {}), time.time(), tid))
        row = c.execute("SELECT job_id, agent_id, title FROM tasks WHERE id=?", (tid,)).fetchone()
    event(row["job_id"], row["agent_id"], f"task.{status}", row["title"], {"task_id": tid})

def job_upsert(job_id, kind, status, spec=None, result=None):
    now = time.time()
    with conn() as c:
        c.execute("""INSERT INTO jobs(id,kind,status,spec,result,created,updated) VALUES(?,?,?,?,?,?,?)
          ON CONFLICT(id) DO UPDATE SET status=excluded.status,
          result=COALESCE(excluded.result, jobs.result), updated=excluded.updated""",
                  (job_id, kind, status, json.dumps(spec) if spec else None,
                   json.dumps(result) if result else None, now, now))
