from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateFilter(str, Enum):
    """A filter for a specific calculation execution state. A description of each state follows. CREATING - The
    calculation is in the process of being created. CREATED - The calculation has been created and is ready to run.
    QUEUED - The calculation has been queued for processing. RUNNING - The calculation is running. CANCELING - A request
    to cancel the calculation has been received and the system is working to stop it. CANCELED - The calculation is no
    longer running as the result of a cancel request. COMPLETED - The calculation has completed without error. FAILED -
    The calculation failed and is no lo"""

    CREATING = "CREATING"
    CREATED = "CREATED"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    CANCELING = "CANCELING"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateFilterOrStr: TypeAlias = Annotated[StateFilter | str, open_enum_validator(StateFilter)]
