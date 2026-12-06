from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class NotebookSessionSummary(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The notebook session ID."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time when the notebook session was created."""


class NotebookSessionSummaryDict(TypedDict):
    session_id: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
