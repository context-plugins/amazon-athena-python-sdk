from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PreparedStatement(SdkBaseModel):
    statement_name: Optional[str] = Field(default=UNSET, alias="StatementName")
    """The name of the prepared statement."""

    query_statement: Optional[str] = Field(default=UNSET, alias="QueryStatement")
    """The query string for the prepared statement."""

    work_group_name: Optional[str] = Field(default=UNSET, alias="WorkGroupName")
    """The name of the workgroup to which the prepared statement belongs."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the prepared statement."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last modified time of the prepared statement."""


class PreparedStatementDict(TypedDict):
    statement_name: NotRequired[str]
    query_statement: NotRequired[str]
    work_group_name: NotRequired[str]
    description: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
