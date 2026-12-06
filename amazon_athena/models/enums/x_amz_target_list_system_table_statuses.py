from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSystemTableStatuses(str, Enum):
    AMAZON_ATHENA_LIST_SYSTEM_TABLE_STATUSES = "AmazonAthena.ListSystemTableStatuses"

    __str__ = str.__str__


XAmzTargetListSystemTableStatusesOrStr: TypeAlias = Annotated[
    XAmzTargetListSystemTableStatuses | str, open_enum_validator(XAmzTargetListSystemTableStatuses)
]
