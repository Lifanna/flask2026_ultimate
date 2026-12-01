from flask import Flask

from flask_migrate import Migrate
from app.extensions.database import db
from app.config.settings import Config
from app.extensions.mail import mail


migrate = Migrate()

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)

    # Presentation modules
    from app.presentation.account.routes import account_bp
    from app.presentation.main.routes import main_bp
    from app.presentation.products.routes import products_bp

    app.register_blueprint(account_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(products_bp)

    from app.middleware.user_action_logging import register_user_action_logging
    register_user_action_logging(app)

    return app
