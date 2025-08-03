# Experiment Tracker

## Overview
A full-featured experiment-tracking platform with:
- Flask backend (SQLAlchemy, migrations, auth, validation)
- React frontend (dashboard, charts)
- Celery background tasks
- Containerized with Docker & docker-compose
- CI via GitHub Actions
- Swagger API docs

## Quick Start
1. Clone repo
2. Copy `.env.example` to `.env` and fill in values
3. `docker-compose up --build`
4. Backend: http://localhost:5000
5. Frontend: http://localhost:3000
