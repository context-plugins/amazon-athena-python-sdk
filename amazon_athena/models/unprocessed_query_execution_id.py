from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedQueryExecutionId(SdkBaseModel):
    query_execution_id: Optional[str] = Field(default=UNSET, alias="QueryExecutionId")
    """The unique identifier of the query execution."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code returned when the query execution failed to process, if applicable."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message returned when the query execution failed to process, if applicable."""


class UnprocessedQueryExecutionIdDict(TypedDict):
    query_execution_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
