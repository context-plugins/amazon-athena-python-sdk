from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The state of the calculation execution. A description of each state follows. CREATING - The calculation is in the
    process of being created. CREATED - The calculation has been created and is ready to run. QUEUED - The calculation
    has been queued for processing. RUNNING - The calculation is running. CANCELING - A request to cancel the
    calculation has been received and the system is working to stop it. CANCELED - The calculation is no longer running
    as the result of a cancel request. COMPLETED - The calculation has completed without error. FAILED - The calculation
    failed and is no longer running."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    CANCELING = "CANCELING"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
