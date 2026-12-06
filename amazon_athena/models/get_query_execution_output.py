from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_execution import QueryExecution, QueryExecutionDict


class GetQueryExecutionOutput(SdkBaseModel):
    query_execution: Optional[QueryExecution] = Field(default=UNSET, alias="QueryExecution")


class GetQueryExecutionOutputDict(TypedDict):
    query_execution: NotRequired[QueryExecutionDict]
