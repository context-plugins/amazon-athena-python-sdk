from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prepared_statement import PreparedStatement, PreparedStatementDict
from .unprocessed_prepared_statement_name import UnprocessedPreparedStatementName, UnprocessedPreparedStatementNameDict


class BatchGetPreparedStatementOutput(SdkBaseModel):
    prepared_statements: Optional[list[PreparedStatement]] = Field(default=UNSET, alias="PreparedStatements")
    """The list of prepared statements returned."""

    unprocessed_prepared_statement_names: Optional[list[UnprocessedPreparedStatementName]] = Field(
        default=UNSET, alias="UnprocessedPreparedStatementNames"
    )
    """A list of one or more prepared statements that were requested but could not be returned."""


class BatchGetPreparedStatementOutputDict(TypedDict):
    prepared_statements: NotRequired[list[PreparedStatementDict]]
    unprocessed_prepared_statement_names: NotRequired[list[UnprocessedPreparedStatementNameDict]]
