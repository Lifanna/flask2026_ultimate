from app.models.user import User
from app.extensions.database import db


class UserRepository:

    @staticmethod
    def get_all():
        return User.query.all()

    @staticmethod
    def create(name, email, password_hash):

        user = User(
            name=name,
            email=email,
            password=password_hash
        )

        db.session.add(user)
        db.session.commit()

        return user

    @staticmethod
    def get_by_email(email) -> User:
        return User.query.filter_by(email=email).first()

    @staticmethod
    def get_by_id(user_id) -> User:
        return db.session.get(User, user_id)

    @staticmethod
    def update_password(user, password_hash):
        user.password = password_hash

        db.session.commit()

        return user
