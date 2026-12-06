from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_runtime_statistics import QueryRuntimeStatistics, QueryRuntimeStatisticsDict


class GetQueryRuntimeStatisticsOutput(SdkBaseModel):
    query_runtime_statistics: Optional[QueryRuntimeStatistics] = Field(default=UNSET, alias="QueryRuntimeStatistics")


class GetQueryRuntimeStatisticsOutputDict(TypedDict):
    query_runtime_statistics: NotRequired[QueryRuntimeStatisticsDict]
