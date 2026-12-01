import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock


class UserActionLogger:
    """One instance per Python process, shared by all requests and threads."""

    _instance = None
    _instance_lock = Lock()

    def __new__(cls):
        with cls._instance_lock:
            if cls._instance is None:
                instance = super().__new__(cls)
                instance._writers = {}
                instance._writers_lock = Lock()
                cls._instance = instance
            return cls._instance

    def _get_writer(self, file_path):
        path = Path(file_path).resolve()
        with self._writers_lock:
            if path not in self._writers:
                path.parent.mkdir(parents=True, exist_ok=True)
                # Separate writers allow several Flask apps to share the singleton.
                writer = logging.Logger(f"user_actions:{path}", level=logging.INFO)
                handler = logging.FileHandler(path, encoding="utf-8")
                handler.setFormatter(logging.Formatter("%(message)s"))
                writer.addHandler(handler)
                writer.propagate = False
                self._writers[path] = writer
            return self._writers[path]

    def log(self, action, *, file_path, user_id=None, method=None,
            status_code=None):
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "user_id": user_id,
            "action": action,
            "method": method,
            "status_code": status_code,
        }
        self._get_writer(file_path).info(json.dumps(record, ensure_ascii=False))

    def close(self, file_path):
        """Release a writer, for example when a test application shuts down."""
        with self._writers_lock:
            writer = self._writers.pop(Path(file_path).resolve(), None)
            if writer is not None:
                for handler in writer.handlers[:]:
                    writer.removeHandler(handler)
                    handler.close()
