from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_runtime_statistics_rows import QueryRuntimeStatisticsRows, QueryRuntimeStatisticsRowsDict
from .query_runtime_statistics_timeline import QueryRuntimeStatisticsTimeline, QueryRuntimeStatisticsTimelineDict
from .query_stage import QueryStage, QueryStageDict


class QueryRuntimeStatistics(SdkBaseModel):
    timeline: Optional[QueryRuntimeStatisticsTimeline] = Field(default=UNSET, alias="Timeline")
    rows: Optional[QueryRuntimeStatisticsRows] = Field(default=UNSET, alias="Rows")
    output_stage: Optional[QueryStage] = Field(default=UNSET, alias="OutputStage")


class QueryRuntimeStatisticsDict(TypedDict):
    timeline: NotRequired[QueryRuntimeStatisticsTimelineDict]
    rows: NotRequired[QueryRuntimeStatisticsRowsDict]
    output_stage: NotRequired[QueryStageDict]
