from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCapacityReservation(str, Enum):
    """The status of the capacity reservation."""

    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    UPDATE_PENDING = "UPDATE_PENDING"

    __str__ = str.__str__


StatusCapacityReservationOrStr: TypeAlias = Annotated[
    StatusCapacityReservation | str, open_enum_validator(StatusCapacityReservation)
]
