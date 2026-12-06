from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_execution import QueryExecution, QueryExecutionDict
from .unprocessed_query_execution_id import UnprocessedQueryExecutionId, UnprocessedQueryExecutionIdDict


class BatchGetQueryExecutionOutput(SdkBaseModel):
    query_executions: Optional[list[QueryExecution]] = Field(default=UNSET, alias="QueryExecutions")
    """Information about a query execution."""

    unprocessed_query_execution_ids: Optional[list[UnprocessedQueryExecutionId]] = Field(
        default=UNSET, alias="UnprocessedQueryExecutionIds"
    )
    """Information about the query executions that failed to run."""


class BatchGetQueryExecutionOutputDict(TypedDict):
    query_executions: NotRequired[list[QueryExecutionDict]]
    unprocessed_query_execution_ids: NotRequired[list[UnprocessedQueryExecutionIdDict]]
