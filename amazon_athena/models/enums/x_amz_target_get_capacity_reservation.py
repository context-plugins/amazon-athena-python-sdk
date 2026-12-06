from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCapacityReservation(str, Enum):
    AMAZON_ATHENA_GET_CAPACITY_RESERVATION = "AmazonAthena.GetCapacityReservation"

    __str__ = str.__str__


XAmzTargetGetCapacityReservationOrStr: TypeAlias = Annotated[
    XAmzTargetGetCapacityReservation | str, open_enum_validator(XAmzTargetGetCapacityReservation)
]
