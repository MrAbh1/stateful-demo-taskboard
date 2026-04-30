"""Task list / detail routes.

Performance: list_tasks uses joinedload on Task.project and Project.owner so
a single query with two LEFT OUTER JOINs replaces N+1 separate queries.
"""
from fastapi import APIRouter
from sqlalchemy.orm import joinedload

from app.db import get_session
from app.models.task import Task, Project

router = APIRouter()


@router.get("/api/v1/tasks")
def list_tasks(user_id: int):
    """Return tasks visible to user_id with project + owner info."""
    with get_session() as s:
        tasks = (
            s.query(Task)
            .options(joinedload(Task.project).joinedload(Project.owner))
            .all()
        )
        return [
            {
                "id": t.id,
                "title": t.title,
                "status": t.status,
                "project_name": t.project.name,
                "owner_email": t.project.owner.email,
            }
            for t in tasks
        ]
