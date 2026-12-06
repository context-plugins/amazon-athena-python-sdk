from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCapacityReservation(str, Enum):
    AMAZON_ATHENA_CREATE_CAPACITY_RESERVATION = "AmazonAthena.CreateCapacityReservation"

    __str__ = str.__str__


XAmzTargetCreateCapacityReservationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCapacityReservation | str, open_enum_validator(XAmzTargetCreateCapacityReservation)
]
