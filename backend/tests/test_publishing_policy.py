import asyncio
from unittest.mock import patch

import pytest
from fastapi import HTTPException

from backend.services import publishing_policy as policy


def test_default_policy_is_drafts_only():
    current = policy.get_policy({})
    assert current["channels"] == {"wordpress": False, "threads": False}
    with pytest.raises(HTTPException) as exc:
        policy.assert_publishing_allowed({}, "threads")
    assert exc.value.status_code == 403


def test_enabling_a_channel_is_recorded_and_scoped():
    update = policy.build_update(policy.get_policy({}), {"wordpress": True}, "admin-1")
    assert update["channels"] == {"wordpress": True, "threads": False}
    assert update["updatedBy"] == "admin-1" and update["updatedAt"]
    project = {policy.FIELD: update}
    policy.assert_publishing_allowed(project, "wordpress")
    with pytest.raises(HTTPException):
        policy.assert_publishing_allowed(project, "threads")


def test_unknown_channel_rejected():
    with pytest.raises(HTTPException) as exc:
        policy.build_update(policy.get_policy({}), {"tiktok": True}, "admin-1")
    assert exc.value.status_code == 422


def test_wordpress_connection_must_belong_to_project():
    from backend.services.blog import cms_publishing_service as cms

    other = {"id": "c1", "project_id": "project-b", "credentials_encrypted": "x"}
    with patch.object(cms, "_get_connection", return_value=other), patch.object(cms.httpx, "AsyncClient") as client:
        result = asyncio.run(cms.publish_post(project_id="project-a", connection_id="c1", title="t", content="c"))
    assert result == {"ok": False, "error": "Connection not found"}
    client.assert_not_called()


def test_publish_route_blocks_public_publish_without_policy():
    from backend.api.routes import blog

    body = blog.PublishRequest(connection_id="c1", title="t", content="c", status="publish")
    with patch.object(blog, "get_project_as_editor", return_value={}), patch.object(
        blog.cms_publishing_service, "publish_post"
    ) as publish:
        with pytest.raises(HTTPException) as exc:
            asyncio.run(blog.publish_to_cms("p1", body, {"uid": "u1"}))
    assert exc.value.status_code == 403
    publish.assert_not_called()
