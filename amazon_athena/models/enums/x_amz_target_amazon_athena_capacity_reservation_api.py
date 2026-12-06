from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaCapacityReservationApi(str, Enum):
    AMAZON_ATHENA_CANCEL_CAPACITY_RESERVATION = "AmazonAthena.CancelCapacityReservation"

    __str__ = str.__str__


XAmzTargetAmazonAthenaCapacityReservationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaCapacityReservationApi | str,
    open_enum_validator(XAmzTargetAmazonAthenaCapacityReservationApi),
]
