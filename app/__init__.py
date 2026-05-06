from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from config import config

db = SQLAlchemy()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "development")

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)

    with app.app_context():
        from . import models
        db.create_all()

    from .routes import main_bp, auth_bp, appointments_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(appointments_bp, url_prefix="/appointments")

    return app
