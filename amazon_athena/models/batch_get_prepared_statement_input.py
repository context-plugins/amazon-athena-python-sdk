from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetPreparedStatementInput(SdkBaseModel):
    prepared_statement_names: list[str] = Field(alias="PreparedStatementNames")
    """A list of prepared statement names to return."""

    work_group: str = Field(alias="WorkGroup")
    """The name of the workgroup to which the prepared statements belong."""


class BatchGetPreparedStatementInputDict(TypedDict):
    prepared_statement_names: list[str]
    work_group: str
