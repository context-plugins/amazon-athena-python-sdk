from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TerminateSessionRequest(SdkBaseModel):
    session_id: str = Field(alias="SessionId")
    """The session ID."""


class TerminateSessionRequestDict(TypedDict):
    session_id: str
