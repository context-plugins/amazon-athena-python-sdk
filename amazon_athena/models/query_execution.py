from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_version import EngineVersion, EngineVersionDict
from .enums.statement_type import StatementTypeOrStr
from .managed_query_results_configuration import ManagedQueryResultsConfiguration, ManagedQueryResultsConfigurationDict
from .query_execution_context import QueryExecutionContext, QueryExecutionContextDict
from .query_execution_statistics import QueryExecutionStatistics, QueryExecutionStatisticsDict
from .query_execution_status import QueryExecutionStatus, QueryExecutionStatusDict
from .query_results_s3_access_grants_configuration import (
    QueryResultsS3AccessGrantsConfiguration,
    QueryResultsS3AccessGrantsConfigurationDict,
)
from .result_configuration import ResultConfiguration, ResultConfigurationDict
from .result_reuse_configuration import ResultReuseConfiguration, ResultReuseConfigurationDict


class QueryExecution(SdkBaseModel):
    query_execution_id: Optional[str] = Field(default=UNSET, alias="QueryExecutionId")
    """The unique identifier for each query execution."""

    query: Optional[str] = Field(default=UNSET, alias="Query")
    """The SQL query statements which the query execution ran."""

    statement_type: Optional[StatementTypeOrStr] = Field(default=UNSET, alias="StatementType")
    """The type of query statement that was run. DDL indicates DDL query statements. DML indicates DML (Data
    Manipulation Language) query statements, such as CREATE TABLE AS SELECT. UTILITY indicates query statements other
    than DDL and DML, such as SHOW CREATE TABLE, EXPLAIN, DESCRIBE, or SHOW TABLES."""

    managed_query_results_configuration: Optional[ManagedQueryResultsConfiguration] = Field(
        default=UNSET, alias="ManagedQueryResultsConfiguration"
    )
    result_configuration: Optional[ResultConfiguration] = Field(default=UNSET, alias="ResultConfiguration")
    result_reuse_configuration: Optional[ResultReuseConfiguration] = Field(
        default=UNSET, alias="ResultReuseConfiguration"
    )
    query_execution_context: Optional[QueryExecutionContext] = Field(default=UNSET, alias="QueryExecutionContext")
    status: Optional[QueryExecutionStatus] = Field(default=UNSET, alias="Status")
    statistics: Optional[QueryExecutionStatistics] = Field(default=UNSET, alias="Statistics")
    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup in which the query ran."""

    engine_version: Optional[EngineVersion] = Field(default=UNSET, alias="EngineVersion")
    execution_parameters: Optional[list[str]] = Field(default=UNSET, alias="ExecutionParameters")
    """A list of values for the parameters in a query. The values are applied sequentially to the parameters in the
    query in the order in which the parameters occur. The list of parameters is not returned in the response."""

    substatement_type: Optional[str] = Field(default=UNSET, alias="SubstatementType")
    """The kind of query statement that was run."""

    query_results_s3_access_grants_configuration: Optional[QueryResultsS3AccessGrantsConfiguration] = Field(
        default=UNSET, alias="QueryResultsS3AccessGrantsConfiguration"
    )


class QueryExecutionDict(TypedDict):
    query_execution_id: NotRequired[str]
    query: NotRequired[str]
    statement_type: NotRequired[StatementTypeOrStr]
    managed_query_results_configuration: NotRequired[ManagedQueryResultsConfigurationDict]
    result_configuration: NotRequired[ResultConfigurationDict]
    result_reuse_configuration: NotRequired[ResultReuseConfigurationDict]
    query_execution_context: NotRequired[QueryExecutionContextDict]
    status: NotRequired[QueryExecutionStatusDict]
    statistics: NotRequired[QueryExecutionStatisticsDict]
    work_group: NotRequired[str]
    engine_version: NotRequired[EngineVersionDict]
    execution_parameters: NotRequired[list[str]]
    substatement_type: NotRequired[str]
    query_results_s3_access_grants_configuration: NotRequired[QueryResultsS3AccessGrantsConfigurationDict]
