from flask import Blueprint, request, jsonify, session
from app.bll.account.user_service import UserService
from app.bll.account.password_reset_service import PasswordResetService
from app.middleware.auth_middleware import login_required

account_bp = Blueprint(
    "account",
    __name__,
    url_prefix="/account"
)


from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash

from app.bll.account.user_service import UserService

account_bp = Blueprint(
    "account",
    __name__,
    url_prefix="/account"
)


@account_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "GET":
        return render_template("account/register.html")

    try:
        user = UserService.register(
            request.form.get("name"),
            request.form.get("email"),
            request.form.get("password")
        )

        flash("Registration successful!", "success")

        return redirect(url_for("account.register"))

    except ValueError as error:
        flash(str(error), "error")

        return render_template("account/register.html"), 400


@account_bp.route("/users", methods=["GET"])
def get_users():

    users = UserService.get_all()

    return jsonify([
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ])

@account_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("account/login.html")

    try:
        user = UserService.login(
            request.form.get("email"),
            request.form.get("password")
        )

        # Создание сессии
        session.clear()
        session["user_id"] = user.id
        session["user_name"] = user.name

        flash("Login successful!", "success")

        return redirect("/")

    except ValueError as error:
        flash(str(error), "error")

        return render_template("account/login.html"), 400


@account_bp.route("/logout")
@login_required
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("account.login"))


@account_bp.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    if request.method == "GET":
        return render_template(
            "account/reset_password.html"
        )

    email = request.form.get("email")

    if not email:
        flash("Email is required", "error")

        return redirect(
            url_for("account.reset_password")
        )

    try:
        PasswordResetService.send_reset_email(email)

        flash(
            "If this email is registered, a password reset link has been sent.",
            "success"
        )

        return redirect(
            url_for("account.login")
        )

    except Exception:
        flash(
            "Unable to send reset email. Please try again later.",
            "error"
        )

        return redirect(
            url_for("account.reset_password")
        )


@account_bp.route(
    "/reset-password/<token>",
    methods=["GET", "POST"]
)
def reset_password_confirm(token):

    if request.method == "GET":

        user = PasswordResetService.verify_token(token)

        if user is None:
            flash(
                "Invalid or expired reset link.",
                "error"
            )

            return redirect(
                url_for("account.reset_password")
            )

        return render_template(
            "account/reset_password_confirm.html",
            token=token
        )

    password = request.form.get("password")
    confirm_password = request.form.get("confirm_password")

    if password != confirm_password:

        flash(
            "Passwords do not match.",
            "error"
        )

        return render_template(
            "account/reset_password_confirm.html",
            token=token
        ), 400

    try:

        PasswordResetService.reset_password(
            token,
            password
        )

        flash(
            "Password successfully changed!",
            "success"
        )

        return redirect(
            url_for("account.login")
        )

    except ValueError as error:

        flash(str(error), "error")

        return redirect(
            url_for("account.reset_password")
        )
