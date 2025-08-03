from pydantic import BaseModel

class ExperimentIn(BaseModel):
    name: str
    params: dict
    metrics: dict
    git_sha: str | None

class ExperimentOut(ExperimentIn):
    id: int
    created_at: str
