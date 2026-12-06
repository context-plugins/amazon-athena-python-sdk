from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_idle import StateIdleOrStr


class SessionStatus(SdkBaseModel):
    start_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateTime")
    """The date and time that the session started."""

    last_modified_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDateTime")
    """The most recent date and time that the session was modified."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The date and time that the session ended."""

    idle_since_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="IdleSinceDateTime")
    """The date and time starting at which the session became idle. Can be empty if the session is not currently
    idle."""

    state: Optional[StateIdleOrStr] = Field(default=UNSET, alias="State")
    """The state of the session. A description of each state follows. CREATING - The session is being started, including
    acquiring resources. CREATED - The session has been started. IDLE - The session is able to accept a calculation.
    BUSY - The session is processing another task and is unable to accept a calculation. TERMINATING - The session is in
    the process of shutting down. TERMINATED - The session and its resources are no longer running. DEGRADED - The
    session has no healthy coordinators. FAILED - Due to a failure, the session and its resources are no longer
    running."""

    state_change_reason: Optional[str] = Field(default=UNSET, alias="StateChangeReason")
    """The reason for the session state change (for example, canceled because the session was terminated)."""


class SessionStatusDict(TypedDict):
    start_date_time: NotRequired[RFC3339DateTime]
    last_modified_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
    idle_since_date_time: NotRequired[RFC3339DateTime]
    state: NotRequired[StateIdleOrStr]
    state_change_reason: NotRequired[str]
