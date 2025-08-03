from .extensions import celery

@celery.task
def long_running_experiment(name, params):
    # Placeholder for actual experiment logic
    return {"status": "completed", "name": name, "params": params}
