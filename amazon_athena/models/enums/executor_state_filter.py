from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutorStateFilter(str, Enum):
    """A filter for a specific executor state. A description of each state follows. CREATING - The executor is being
    started, including acquiring resources. CREATED - The executor has been started. REGISTERED - The executor has been
    registered. TERMINATING - The executor is in the process of shutting down. TERMINATED - The executor is no longer
    running. FAILED - Due to a failure, the executor is no longer running."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    REGISTERED = "REGISTERED"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"

    __str__ = str.__str__


ExecutorStateFilterOrStr: TypeAlias = Annotated[ExecutorStateFilter | str, open_enum_validator(ExecutorStateFilter)]
