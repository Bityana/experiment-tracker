import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI", "postgresql://user:pass@db:5432/exp_db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CELERY_BROKER_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
    CELERY_RESULT_BACKEND = os.getenv("REDIS_URL", "redis://redis:6379/0")
    SWAGGER = {"title": "Experiment Tracker API", "uiversion": 3}
