from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCapacityReservation(str, Enum):
    AMAZON_ATHENA_UPDATE_CAPACITY_RESERVATION = "AmazonAthena.UpdateCapacityReservation"

    __str__ = str.__str__


XAmzTargetUpdateCapacityReservationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCapacityReservation | str, open_enum_validator(XAmzTargetUpdateCapacityReservation)
]
