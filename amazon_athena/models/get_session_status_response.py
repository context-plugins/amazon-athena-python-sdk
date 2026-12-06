from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_status import SessionStatus, SessionStatusDict


class GetSessionStatusResponse(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The session ID."""

    status: Optional[SessionStatus] = Field(default=UNSET, alias="Status")


class GetSessionStatusResponseDict(TypedDict):
    session_id: NotRequired[str]
    status: NotRequired[SessionStatusDict]
