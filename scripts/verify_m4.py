"""Manual verification script for M4 lifecycle endpoints."""

import json
import os
import urllib.error
import urllib.request

from sqlalchemy import create_engine, text

BASE = "http://localhost:8000"
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:postgres@postgres:5432/job_orchestrator",
)


def post(path: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(
        BASE + path,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    return json.loads(urllib.request.urlopen(req).read())


def set_status(job_id: str, status: str) -> None:
    engine = create_engine(DATABASE_URL)
    with engine.begin() as conn:
        conn.execute(
            text("UPDATE jobs SET status = :status WHERE id = :id"),
            {"status": status, "id": job_id},
        )


def main() -> None:
    job = post("/jobs", {"type": "test", "payload": {}})
    job_id = job["id"]
    cancelled = post(f"/jobs/{job_id}/cancel")
    assert cancelled["status"] == "cancelled"
    print("OK cancel pending -> cancelled")

    try:
        post(f"/jobs/{job_id}/cancel")
        raise AssertionError("expected 409")
    except urllib.error.HTTPError as exc:
        assert exc.code == 409
    print("OK cancel cancelled -> 409")

    job2 = post("/jobs", {"type": "test", "payload": {}})
    job2_id = job2["id"]
    set_status(job2_id, "failed")
    retried = post(f"/jobs/{job2_id}/retry")
    assert retried["status"] == "pending" and retried["attempt_count"] == 0
    print("OK retry failed -> pending, attempt_count=0")

    try:
        post(f"/jobs/{job2_id}/retry")
        raise AssertionError("expected 409")
    except urllib.error.HTTPError as exc:
        assert exc.code == 409
    print("OK retry pending -> 409")

    job3 = post("/jobs", {"type": "test", "payload": {}})
    job3_id = job3["id"]
    set_status(job3_id, "running")
    cancelled_running = post(f"/jobs/{job3_id}/cancel")
    assert cancelled_running["status"] == "cancelled"
    print("OK cancel running -> cancelled")

    print("All M4 checks passed")


if __name__ == "__main__":
    main()
