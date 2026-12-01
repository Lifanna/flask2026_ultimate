import hashlib
from app.dal.account.repository import UserRepository
from app.models.user import User
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


class UserService:
    @staticmethod
    def register(name, email, password):
        if not name or not email or not password:
            raise ValueError("All fields are required")

        if "@" not in email:
            raise ValueError("Invalid email")

        # SHA-256 password hashing
        password_hash = generate_password_hash(password)

        return UserRepository.create(
            name,
            email,
            password_hash
        )

    @staticmethod
    def get_all():
        return UserRepository.get_all()
    

    @staticmethod
    def login(email, password) -> User:

        if not email or not password:
            raise ValueError("Email and password are required")

        user = UserRepository.get_by_email(email)

        if user is None:
            raise ValueError("Invalid email or password")

        if not check_password_hash(user.password, password):
            raise ValueError("Invalid email or password")

        return user
