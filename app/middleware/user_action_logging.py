from pathlib import Path

from flask import g, request, session

from app.infrastructure.logging import UserActionLogger


def register_user_action_logging(app):
    app.config.setdefault("USER_ACTION_LOG_PATH", str(Path(app.instance_path) / "logs" / "user_actions.log"))
    logger = UserActionLogger()
    app.extensions["user_action_logger"] = logger

    @app.before_request
    def remember_user():
        # Preserve identity when logout clears the session.
        g.action_user_id = session.get("user_id")

    @app.after_request
    def log_user_action(response):
        if request.endpoint == "static":
            return response
        try:
            logger.log(
                request.endpoint or "unknown_route",
                file_path=app.config["USER_ACTION_LOG_PATH"],
                user_id=session.get("user_id", g.get("action_user_id")),
                method=request.method,
                status_code=response.status_code,
            )
        except (OSError, ValueError):
            app.logger.exception("Could not write user action log")
        return response
