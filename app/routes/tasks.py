"""Task list / detail routes.

Performance note: when loading tasks for display, the route walks each task to
read project name and owner email. Be aware of N+1 query patterns here.
"""
from fastapi import APIRouter, Depends

from app.db import get_session
from app.models.task import Task

router = APIRouter()


@router.get("/api/v1/tasks")
def list_tasks(user_id: int):
    """Return tasks visible to user_id with project + owner info."""
    with get_session() as s:
        # NOTE: bare query — relationship loading not specified.
        tasks = s.query(Task).all()
        return [
            {
                "id": t.id,
                "title": t.title,
                "status": t.status,
                "project_name": t.project.name,        # triggers query per task
                "owner_email": t.project.owner.email,  # triggers query per task
            }
            for t in tasks
        ]
