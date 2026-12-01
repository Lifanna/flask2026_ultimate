import json
from uuid import uuid4
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from flask import Flask, session

from app.infrastructure.logging import UserActionLogger
from app.middleware.user_action_logging import register_user_action_logging


class UserActionLoggerTests(unittest.TestCase):
    def setUp(self):
        test_root = Path(__file__).resolve().parent
        self.directory = test_root / f"logger_test_{uuid4().hex}"
        self.directory.mkdir()
        self.path = self.directory / "actions.log"

    def tearDown(self):
        UserActionLogger().close(self.path)
        self.path.unlink(missing_ok=True)
        self.directory.rmdir()

    def test_singleton_across_threads_and_one_record_per_call(self):
        def write(index):
            logger = UserActionLogger()
            logger.log("view", file_path=self.path, user_id=index)
            return logger

        with ThreadPoolExecutor(max_workers=8) as pool:
            instances = list(pool.map(write, range(40)))
        self.assertTrue(all(instance is UserActionLogger() for instance in instances))
        records = self.records()
        self.assertEqual(len(records), 40)
        self.assertEqual({r["user_id"] for r in records}, set(range(40)))

    def records(self):
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines()]

    def test_guest_login_logout_and_rejected_action(self):
        app = Flask(__name__)
        app.config.update(TESTING=True, SECRET_KEY="test", USER_ACTION_LOG_PATH=str(self.path))
        register_user_action_logging(app)

        @app.route("/action", methods=["GET", "POST"])
        def action():
            return "ok"

        @app.post("/login")
        def login():
            session["user_id"] = 7
            return "ok"

        @app.post("/logout")
        def logout():
            session.clear()
            return "ok"

        client = app.test_client()
        client.get("/action?secret=hidden")
        client.post("/login", data={"password": "hidden"})
        client.post("/action")
        client.post("/logout")
        client.get("/missing")
        records = self.records()
        self.assertEqual([r["user_id"] for r in records], [None, 7, 7, 7, None])
        self.assertEqual(records[-1]["status_code"], 404)
        self.assertEqual(records[2]["method"], "POST")
        self.assertNotIn("hidden", self.path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
