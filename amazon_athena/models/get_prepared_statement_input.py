from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPreparedStatementInput(SdkBaseModel):
    statement_name: str = Field(alias="StatementName")
    """The name of the prepared statement to retrieve."""

    work_group: str = Field(alias="WorkGroup")
    """The workgroup to which the statement to be retrieved belongs."""


class GetPreparedStatementInputDict(TypedDict):
    statement_name: str
    work_group: str
