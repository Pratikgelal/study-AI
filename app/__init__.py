import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from config import config

db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()


def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'
    login_manager.login_message_category = 'info'

    # Import auth module so the @login_manager.user_loader decorator
    # actually runs and registers itself — without this import,
    # Flask-Login has no user loader and raises on every request.
    from app import auth  # noqa: F401

    # Register blueprints
    from app.routes.main_routes import main_bp
    from app.routes.ai_routes import ai_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(ai_bp, url_prefix='/ai')

    # Register Jinja2 custom filters
    import json as _json

    @app.template_filter('from_json')
    def from_json_filter(value):
        return _json.loads(value)

    @app.template_global('enumerate')
    def jinja_enumerate(iterable, start=0):
        return enumerate(iterable, start)

    # Create tables
    with app.app_context():
        db.create_all()

    return app
