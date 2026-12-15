"""Tiny background job runner with progress + log, polled by the UI."""
import threading
import time
import traceback
import uuid

_jobs: dict[str, dict] = {}
_lock = threading.Lock()


def start(kind: str, fn, *args, **kw) -> str:
    jid = uuid.uuid4().hex[:10]
    job = {"id": jid, "kind": kind, "status": "running", "progress": 0.0, "log": [], "result": None,
           "error": None, "started": time.time()}
    with _lock:
        _jobs[jid] = job

    def log(msg: str):
        job["log"].append(f"{time.strftime('%H:%M:%S')}  {msg}")

    def progress(x: float):
        job["progress"] = max(job["progress"], min(1.0, float(x)))

    def runner():
        try:
            job["result"] = fn(*args, log=log, progress=progress, job_id=jid, **kw)
            job["progress"] = 1.0
            job["status"] = "done"
        except Exception as e:
            job["error"] = str(e)
            job["status"] = "error"
            log("ERROR: " + str(e))
            traceback.print_exc()

    threading.Thread(target=runner, daemon=True).start()
    return jid


def get(jid: str) -> dict | None:
    return _jobs.get(jid)
