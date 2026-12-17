import json
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from httpx import ASGITransport, AsyncClient

from app.main import app


class TaskCompletionTests(unittest.IsolatedAsyncioTestCase):
    async def test_completion_persists_status_and_timestamp(self):
        directory = self.enterContext(TemporaryDirectory())
        data_file = Path(directory) / "tasks.json"
        self.enterContext(patch("app.store.DATA_FILE", data_file))

        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            created = await client.post("/tasks", json={"title": "Complete this task"})
            self.assertEqual(created.status_code, 201)
            task = created.json()
            self.assertEqual((task["status"], task["completed_at"]), ("open", None))
            path = f"/tasks/{task['id']}"

            completed = await client.post(f"{path}/complete")
            self.assertEqual(completed.status_code, 200)
            payload = completed.json()
            self.assertEqual(payload["status"], "done")
            self.assertIsNotNone(payload["completed_at"])
            completed_at = datetime.fromisoformat(payload["completed_at"])
            self.assertEqual(completed_at.utcoffset(), timedelta(0))

            queried = await client.get(path)
            self.assertEqual(queried.status_code, 200)

        (stored_task,) = json.loads(data_file.read_text(encoding="utf-8"))
        records = {"GET response": queried.json(), "JSON file": stored_task}
        for source, record in records.items():
            with self.subTest(source=source):
                timestamp = record["completed_at"]
                saved_at = datetime.fromisoformat(timestamp) if timestamp else None
                self.assertEqual(
                    (record["id"], record["status"], saved_at),
                    (task["id"], "done", completed_at),
                )
