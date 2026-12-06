from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .athena_error import AthenaError, AthenaErrorDict
from .enums.state_amazon_athena_query_executions_api import StateAmazonAthenaQueryExecutionsApiOrStr


class QueryExecutionStatus(SdkBaseModel):
    state: Optional[StateAmazonAthenaQueryExecutionsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of query execution. QUEUED indicates that the query has been submitted to the service, and Athena will
    execute the query as soon as resources are available. RUNNING indicates that the query is in execution phase.
    SUCCEEDED indicates that the query completed without errors. FAILED indicates that the query experienced an error
    and did not complete processing. CANCELLED indicates that a user input interrupted query execution. For queries that
    experience certain transient errors, the state transitions from RUNNING back to QUEUED. The FAILED state is always
    terminal with no automatic retr"""

    state_change_reason: Optional[str] = Field(default=UNSET, alias="StateChangeReason")
    """Further detail about the status of the query."""

    submission_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SubmissionDateTime")
    """The date and time that the query was submitted."""

    completion_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletionDateTime")
    """The date and time that the query completed."""

    athena_error: Optional[AthenaError] = Field(default=UNSET, alias="AthenaError")


class QueryExecutionStatusDict(TypedDict):
    state: NotRequired[StateAmazonAthenaQueryExecutionsApiOrStr]
    state_change_reason: NotRequired[str]
    submission_date_time: NotRequired[RFC3339DateTime]
    completion_date_time: NotRequired[RFC3339DateTime]
    athena_error: NotRequired[AthenaErrorDict]
