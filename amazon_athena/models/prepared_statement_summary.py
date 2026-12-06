from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PreparedStatementSummary(SdkBaseModel):
    statement_name: Optional[str] = Field(default=UNSET, alias="StatementName")
    """The name of the prepared statement."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last modified time of the prepared statement."""


class PreparedStatementSummaryDict(TypedDict):
    statement_name: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
