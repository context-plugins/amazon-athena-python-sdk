from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_idle import StateIdleOrStr


class StartSessionResponse(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The session ID."""

    state: Optional[StateIdleOrStr] = Field(default=UNSET, alias="State")
    """The state of the session. A description of each state follows. CREATING - The session is being started, including
    acquiring resources. CREATED - The session has been started. IDLE - The session is able to accept a calculation.
    BUSY - The session is processing another task and is unable to accept a calculation. TERMINATING - The session is in
    the process of shutting down. TERMINATED - The session and its resources are no longer running. DEGRADED - The
    session has no healthy coordinators. FAILED - Due to a failure, the session and its resources are no longer
    running."""


class StartSessionResponseDict(TypedDict):
    session_id: NotRequired[str]
    state: NotRequired[StateIdleOrStr]
