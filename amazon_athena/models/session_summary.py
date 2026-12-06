from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_version import EngineVersion, EngineVersionDict
from .session_status import SessionStatus, SessionStatusDict


class SessionSummary(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The session ID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The session description."""

    engine_version: Optional[EngineVersion] = Field(default=UNSET, alias="EngineVersion")
    notebook_version: Optional[str] = Field(default=UNSET, alias="NotebookVersion")
    """The notebook version."""

    status: Optional[SessionStatus] = Field(default=UNSET, alias="Status")


class SessionSummaryDict(TypedDict):
    session_id: NotRequired[str]
    description: NotRequired[str]
    engine_version: NotRequired[EngineVersionDict]
    notebook_version: NotRequired[str]
    status: NotRequired[SessionStatusDict]
