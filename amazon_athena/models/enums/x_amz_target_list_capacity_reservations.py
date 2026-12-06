from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCapacityReservations(str, Enum):
    AMAZON_ATHENA_LIST_CAPACITY_RESERVATIONS = "AmazonAthena.ListCapacityReservations"

    __str__ = str.__str__


XAmzTargetListCapacityReservationsOrStr: TypeAlias = Annotated[
    XAmzTargetListCapacityReservations | str, open_enum_validator(XAmzTargetListCapacityReservations)
]
