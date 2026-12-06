from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSessionStatusRequest(SdkBaseModel):
    session_id: str = Field(alias="SessionId")
    """The session ID."""


class GetSessionStatusRequestDict(TypedDict):
    session_id: str
