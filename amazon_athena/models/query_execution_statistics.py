from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result_reuse_information import ResultReuseInformation, ResultReuseInformationDict


class QueryExecutionStatistics(SdkBaseModel):
    engine_execution_time_in_millis: Optional[int] = Field(default=UNSET, alias="EngineExecutionTimeInMillis")
    """The number of milliseconds that the query took to execute."""

    data_scanned_in_bytes: Optional[int] = Field(default=UNSET, alias="DataScannedInBytes")
    """The number of bytes in the data that was queried."""

    data_manifest_location: Optional[str] = Field(default=UNSET, alias="DataManifestLocation")
    """The location and file name of a data manifest file. The manifest file is saved to the Athena query results
    location in Amazon S3. The manifest file tracks files that the query wrote to Amazon S3. If the query fails, the
    manifest file also tracks files that the query intended to write. The manifest is useful for identifying orphaned
    files resulting from a failed query. For more information, see Working with Query Results, Output Files, and Query
    History in the Amazon Athena User Guide."""

    total_execution_time_in_millis: Optional[int] = Field(default=UNSET, alias="TotalExecutionTimeInMillis")
    """The number of milliseconds that Athena took to run the query."""

    query_queue_time_in_millis: Optional[int] = Field(default=UNSET, alias="QueryQueueTimeInMillis")
    """The number of milliseconds that the query was in your query queue waiting for resources. Note that if transient
    errors occur, Athena might automatically add the query back to the queue."""

    service_pre_processing_time_in_millis: Optional[int] = Field(
        default=UNSET, alias="ServicePreProcessingTimeInMillis"
    )
    """The number of milliseconds that Athena took to preprocess the query before submitting the query to the query
    engine."""

    query_planning_time_in_millis: Optional[int] = Field(default=UNSET, alias="QueryPlanningTimeInMillis")
    """The number of milliseconds that Athena took to plan the query processing flow. This includes the time spent
    retrieving table partitions from the data source. Note that because the query engine performs the query planning,
    query planning time is a subset of engine processing time."""

    service_processing_time_in_millis: Optional[int] = Field(default=UNSET, alias="ServiceProcessingTimeInMillis")
    """The number of milliseconds that Athena took to finalize and publish the query results after the query engine
    finished running the query."""

    result_reuse_information: Optional[ResultReuseInformation] = Field(default=UNSET, alias="ResultReuseInformation")
    dpu_count: Optional[float] = Field(default=UNSET, alias="DpuCount")
    """The number of Data Processing Units (DPUs) that Athena used to run the query."""


class QueryExecutionStatisticsDict(TypedDict):
    engine_execution_time_in_millis: NotRequired[int]
    data_scanned_in_bytes: NotRequired[int]
    data_manifest_location: NotRequired[str]
    total_execution_time_in_millis: NotRequired[int]
    query_queue_time_in_millis: NotRequired[int]
    service_pre_processing_time_in_millis: NotRequired[int]
    query_planning_time_in_millis: NotRequired[int]
    service_processing_time_in_millis: NotRequired[int]
    result_reuse_information: NotRequired[ResultReuseInformationDict]
    dpu_count: NotRequired[float]
