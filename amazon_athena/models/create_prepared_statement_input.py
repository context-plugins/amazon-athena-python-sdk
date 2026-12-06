from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePreparedStatementInput(SdkBaseModel):
    statement_name: str = Field(alias="StatementName")
    """The name of the prepared statement."""

    work_group: str = Field(alias="WorkGroup")
    """The name of the workgroup to which the prepared statement belongs."""

    query_statement: str = Field(alias="QueryStatement")
    """The query string for the prepared statement."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the prepared statement."""


class CreatePreparedStatementInputDict(TypedDict):
    statement_name: str
    work_group: str
    query_statement: str
    description: NotRequired[str]
