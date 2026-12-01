from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from werkzeug.security import generate_password_hash

from flask import current_app

from app.dal.account.repository import UserRepository
from app.bll.email.email_service import EmailService


class PasswordResetService:

    TOKEN_SALT = "password-reset"
    TOKEN_MAX_AGE = 1800  # 30 минут

    @staticmethod
    def generate_token(user):

        serializer = URLSafeTimedSerializer(
            current_app.config["SECRET_KEY"]
        )

        token = serializer.dumps(
            {
                "user_id": user.id,
                "email": user.email,
                "purpose": "password-reset"
            },
            salt=PasswordResetService.TOKEN_SALT
        )

        return token

    @staticmethod
    def verify_token(token):

        serializer = URLSafeTimedSerializer(
            current_app.config["SECRET_KEY"]
        )

        try:
            data = serializer.loads(
                token,
                salt=PasswordResetService.TOKEN_SALT,
                max_age=PasswordResetService.TOKEN_MAX_AGE
            )

            if data.get("purpose") != "password-reset":
                return None

            user = UserRepository.get_by_id(data["user_id"])

            if user is None or user.email != data["email"]:
                return None

            return user

        except (BadSignature, SignatureExpired, KeyError, TypeError):
            return None

    @staticmethod
    def send_reset_email(email):

        user = UserRepository.get_by_email(email)

        # Не раскрываем, существует ли такой email.
        if user is None:
            return

        token = PasswordResetService.generate_token(user)

        from flask import url_for

        reset_url = url_for(
            "account.reset_password_confirm",
            token=token,
            _external=True
        )

        subject = "Password Reset"

        body = f"""
        Hello, {user.name}!

        You requested a password reset.

        Follow this link to reset your password:

        {reset_url}

        This link expires in 30 minutes.

        If you did not request a password reset,
        you can ignore this email.
        """

        EmailService.send_email(
            user.email,
            subject,
            body
        )

    @staticmethod
    def reset_password(token, new_password):

        if not new_password or len(new_password) < 8:
            raise ValueError(
                "Password must contain at least 8 characters"
            )

        user = PasswordResetService.verify_token(token)

        if user is None:
            raise ValueError(
                "Invalid or expired reset link"
            )

        password_hash = generate_password_hash(new_password)

        UserRepository.update_password(
            user,
            password_hash
        )

        return user
