#!/usr/bin/env python3
"""Zero-dependency runner for any Giky API prompt (Python 3.9+)."""
import json, os, sys, time, urllib.request, uuid

API_KEY = os.environ.get("GIKY_API_KEY", "").strip()
BASE = os.environ.get("GIKY_BASE_URL", "https://gikyapi.com").rstrip("/")

def run_task(model: str, operation: str, prompt: str, extra: dict | None = None):
    if not API_KEY:
        raise SystemExit("Set GIKY_API_KEY first (get one at https://gikyapi.com/pricing/)")
    payload = {"model": model, "operation": operation, "input": {"prompt": prompt, **(extra or {})}}
    req = urllib.request.Request(
        f"{BASE}/v1/tasks",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Idempotency-Key": str(uuid.uuid4()),
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        created = json.loads(r.read().decode())
    task_id = created.get("task_id") or created.get("id")
    print(f"Submitted task_id={task_id} model={model}")
    while True:
        preq = urllib.request.Request(f"{BASE}/v1/tasks/{task_id}", headers={"Authorization": f"Bearer {API_KEY}"})
        with urllib.request.urlopen(preq, timeout=30) as r:
            task = json.loads(r.read().decode())
        st = str(task.get("status", "")).lower()
        if st in ("succeeded", "completed", "failed", "canceled", "cancelled"):
            print(json.dumps(task, indent=2))
            return task
        time.sleep(3)

if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv) > 1 else "nano-banana-3"
    op = sys.argv[2] if len(sys.argv) > 2 else "text-to-image"
    prompt = sys.argv[3] if len(sys.argv) > 3 else "Editorial product photo of a matte black espresso machine on travertine"
    run_task(model, op, prompt)
