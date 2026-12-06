from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetQueryRuntimeStatisticsInput(SdkBaseModel):
    query_execution_id: str = Field(alias="QueryExecutionId")
    """The unique ID of the query execution."""


class GetQueryRuntimeStatisticsInputDict(TypedDict):
    query_execution_id: str
