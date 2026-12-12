"""Project publishing policy: which channels Echo may publish to directly."""
import asyncio

from fastapi import APIRouter
from pydantic import BaseModel

from backend.api.deps import get_project_as_admin, get_project_as_member
from backend.middleware.auth import CurrentUser
from backend.services import firebase_service, publishing_policy

router = APIRouter(tags=["publishing"])


class PolicyUpdate(BaseModel):
    channels: dict[str, bool]


@router.get("/projects/{project_id}/publishing-policy")
async def read_policy(project_id: str, user: CurrentUser):
    project = get_project_as_member(project_id, user["uid"])
    return publishing_policy.get_policy(project)


@router.patch("/projects/{project_id}/publishing-policy")
async def update_policy(project_id: str, body: PolicyUpdate, user: CurrentUser):
    project = get_project_as_admin(project_id, user["uid"])
    policy = publishing_policy.build_update(publishing_policy.get_policy(project), body.channels, user["uid"])
    await asyncio.to_thread(firebase_service.update_project, project_id, {publishing_policy.FIELD: policy})
    return policy
