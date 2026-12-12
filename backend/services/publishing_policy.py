"""
Per-project, per-channel publishing policy.

Echo produces drafts by default. Publishing publicly to a channel is allowed
only after a project admin turns that channel on; the change is recorded with
who made it and when.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from fastapi import HTTPException

Channel = Literal["wordpress", "threads"]
CHANNELS: tuple[Channel, ...] = ("wordpress", "threads")
FIELD = "publishingPolicy"


def get_policy(project: dict) -> dict:
    stored = project.get(FIELD) or {}
    return {
        "channels": {channel: bool((stored.get("channels") or {}).get(channel, False)) for channel in CHANNELS},
        "updatedBy": stored.get("updatedBy"),
        "updatedAt": stored.get("updatedAt"),
    }


def build_update(current: dict, channels: dict[str, bool], uid: str) -> dict:
    merged = dict(current["channels"])
    for channel, enabled in channels.items():
        if channel not in CHANNELS:
            raise HTTPException(status_code=422, detail=f"Unknown channel: {channel}")
        merged[channel] = bool(enabled)
    return {"channels": merged, "updatedBy": uid, "updatedAt": datetime.now(timezone.utc).isoformat()}


def assert_publishing_allowed(project: dict, channel: Channel) -> None:
    if not get_policy(project)["channels"][channel]:
        raise HTTPException(
            status_code=403,
            detail=(
                f"Publishing to {channel} is turned off for this project. Echo will keep it as a draft. "
                "A project admin can enable this channel in Settings → Publishing."
            ),
        )
