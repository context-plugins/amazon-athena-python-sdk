from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonAthenaQueryExecutionsApi(str, Enum):
    """The state of query execution. QUEUED indicates that the query has been submitted to the service, and Athena will
    execute the query as soon as resources are available. RUNNING indicates that the query is in execution phase.
    SUCCEEDED indicates that the query completed without errors. FAILED indicates that the query experienced an error
    and did not complete processing. CANCELLED indicates that a user input interrupted query execution. For queries that
    experience certain transient errors, the state transitions from RUNNING back to QUEUED. The FAILED state is always
    terminal with no automatic retr"""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StateAmazonAthenaQueryExecutionsApiOrStr: TypeAlias = Annotated[
    StateAmazonAthenaQueryExecutionsApi | str, open_enum_validator(StateAmazonAthenaQueryExecutionsApi)
]
