from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetQueryExecutionInput(SdkBaseModel):
    query_execution_ids: list[str] = Field(alias="QueryExecutionIds")
    """An array of query execution IDs."""


class BatchGetQueryExecutionInputDict(TypedDict):
    query_execution_ids: list[str]
