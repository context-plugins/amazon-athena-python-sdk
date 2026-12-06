from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryRuntimeStatisticsTimeline(SdkBaseModel):
    query_queue_time_in_millis: Optional[int] = Field(default=UNSET, alias="QueryQueueTimeInMillis")
    """The number of milliseconds that the query was in your query queue waiting for resources. Note that if transient
    errors occur, Athena might automatically add the query back to the queue."""

    service_pre_processing_time_in_millis: Optional[int] = Field(
        default=UNSET, alias="ServicePreProcessingTimeInMillis"
    )
    """The number of milliseconds that Athena spends on preprocessing before it submits the query to the engine."""

    query_planning_time_in_millis: Optional[int] = Field(default=UNSET, alias="QueryPlanningTimeInMillis")
    """The number of milliseconds that Athena took to plan the query processing flow. This includes the time spent
    retrieving table partitions from the data source. Note that because the query engine performs the query planning,
    query planning time is a subset of engine processing time."""

    engine_execution_time_in_millis: Optional[int] = Field(default=UNSET, alias="EngineExecutionTimeInMillis")
    """The number of milliseconds that the query took to execute."""

    service_processing_time_in_millis: Optional[int] = Field(default=UNSET, alias="ServiceProcessingTimeInMillis")
    """The number of milliseconds that Athena took to finalize and publish the query results after the query engine
    finished running the query."""

    total_execution_time_in_millis: Optional[int] = Field(default=UNSET, alias="TotalExecutionTimeInMillis")
    """The number of milliseconds that Athena took to run the query."""


class QueryRuntimeStatisticsTimelineDict(TypedDict):
    query_queue_time_in_millis: NotRequired[int]
    service_pre_processing_time_in_millis: NotRequired[int]
    query_planning_time_in_millis: NotRequired[int]
    engine_execution_time_in_millis: NotRequired[int]
    service_processing_time_in_millis: NotRequired[int]
    total_execution_time_in_millis: NotRequired[int]
