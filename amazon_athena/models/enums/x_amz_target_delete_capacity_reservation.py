from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCapacityReservation(str, Enum):
    AMAZON_ATHENA_DELETE_CAPACITY_RESERVATION = "AmazonAthena.DeleteCapacityReservation"

    __str__ = str.__str__


XAmzTargetDeleteCapacityReservationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCapacityReservation | str, open_enum_validator(XAmzTargetDeleteCapacityReservation)
]
