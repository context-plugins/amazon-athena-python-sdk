from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutorType(str, Enum):
    """The type of executor used for the application (COORDINATOR, GATEWAY, or WORKER)."""

    COORDINATOR = "COORDINATOR"
    GATEWAY = "GATEWAY"
    WORKER = "WORKER"

    __str__ = str.__str__


ExecutorTypeOrStr: TypeAlias = Annotated[ExecutorType | str, open_enum_validator(ExecutorType)]
