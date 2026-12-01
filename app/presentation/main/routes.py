from flask import Blueprint, request, render_template
from app.bll.account.user_service import UserService
from app.middleware.auth_middleware import login_required

main_bp = Blueprint(
    "main",
    __name__,
    url_prefix="/"
)


@main_bp.route("/", methods=["GET"])
def index():
    return render_template("main/index2.html")
