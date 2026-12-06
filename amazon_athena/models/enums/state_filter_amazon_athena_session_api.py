from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateFilterAmazonAthenaSessionApi(str, Enum):
    """A filter for a specific session state. A description of each state follows. CREATING - The session is being
    started, including acquiring resources. CREATED - The session has been started. IDLE - The session is able to accept
    a calculation. BUSY - The session is processing another task and is unable to accept a calculation. TERMINATING -
    The session is in the process of shutting down. TERMINATED - The session and its resources are no longer running.
    DEGRADED - The session has no healthy coordinators. FAILED - Due to a failure, the session and its resources are no
    longer running."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    IDLE = "IDLE"
    BUSY = "BUSY"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    DEGRADED = "DEGRADED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateFilterAmazonAthenaSessionApiOrStr: TypeAlias = Annotated[
    StateFilterAmazonAthenaSessionApi | str, open_enum_validator(StateFilterAmazonAthenaSessionApi)
]
