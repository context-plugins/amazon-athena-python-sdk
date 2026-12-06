from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_configuration import EngineConfiguration, EngineConfigurationDict
from .query_execution_context import QueryExecutionContext, QueryExecutionContextDict
from .result_configuration import ResultConfiguration, ResultConfigurationDict
from .result_reuse_configuration import ResultReuseConfiguration, ResultReuseConfigurationDict


class StartQueryExecutionInput(SdkBaseModel):
    query_string: str = Field(alias="QueryString")
    """The SQL query statements to be executed."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the query is idempotent (executes only once).
    If another StartQueryExecution request is received, the same response is returned and another query is not created.
    An error is returned if a parameter, such as QueryString, has changed. A call to StartQueryExecution that uses a
    previous client request token returns the same QueryExecutionId even if the requester doesn't have permission on the
    tables specified in QueryString. This token is listed as not required because Amazon Web Services SDKs (for example
    the Amazon Web Services"""

    query_execution_context: Optional[QueryExecutionContext] = Field(default=UNSET, alias="QueryExecutionContext")
    result_configuration: Optional[ResultConfiguration] = Field(default=UNSET, alias="ResultConfiguration")
    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup in which the query is being started."""

    execution_parameters: Optional[list[str]] = Field(default=UNSET, alias="ExecutionParameters")
    """A list of values for the parameters in a query. The values are applied sequentially to the parameters in the
    query in the order in which the parameters occur."""

    result_reuse_configuration: Optional[ResultReuseConfiguration] = Field(
        default=UNSET, alias="ResultReuseConfiguration"
    )
    engine_configuration: Optional[EngineConfiguration] = Field(default=UNSET, alias="EngineConfiguration")


class StartQueryExecutionInputDict(TypedDict):
    query_string: str
    client_request_token: NotRequired[str]
    query_execution_context: NotRequired[QueryExecutionContextDict]
    result_configuration: NotRequired[ResultConfigurationDict]
    work_group: NotRequired[str]
    execution_parameters: NotRequired[list[str]]
    result_reuse_configuration: NotRequired[ResultReuseConfigurationDict]
    engine_configuration: NotRequired[EngineConfigurationDict]
