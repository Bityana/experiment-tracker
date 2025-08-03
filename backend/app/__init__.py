from flask import Flask
from .config import Config
from .extensions import db, migrate, login_manager, celery, swagger
from .auth.routes import auth_bp
from .experiments.routes import exp_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    celery.conf.update(app.config)
    swagger.init_app(app)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(exp_bp, url_prefix="/experiments")
    return app
