import unittest
from unittest.mock import patch

from httpx import ASGITransport, AsyncClient

from app.main import app


class TaskStatusTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        tasks = [
            {
                "id": task_id,
                "title": f"Task {task_id}",
                "description": "",
                "status": status,
                "priority": "medium",
                "created_at": "2026-01-01T00:00:00Z",
            }
            for task_id, status in enumerate(("open", "done", "open"), start=1)
        ]
        self.enterContext(patch("app.service.load_tasks", return_value=tasks))

    async def asyncSetUp(self):
        self.client = await self.enterAsyncContext(
            AsyncClient(transport=ASGITransport(app=app), base_url="http://test")
        )

    async def test_open_filter_returns_only_open_tasks(self):
        await self.assert_tasks("/tasks?status=open", [(1, "open"), (3, "open")])

    async def test_done_filter_returns_only_done_tasks(self):
        await self.assert_tasks("/tasks?status=done", [(2, "done")])

    async def test_without_status_filter_returns_all_tasks(self):
        await self.assert_tasks("/tasks", [(1, "open"), (2, "done"), (3, "open")])

    async def assert_tasks(self, path, expected):
        response = await self.client.get(path)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [(task["id"], task["status"]) for task in response.json()], expected
        )
