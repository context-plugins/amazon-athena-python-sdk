from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSessionStatus(str, Enum):
    AMAZON_ATHENA_GET_SESSION_STATUS = "AmazonAthena.GetSessionStatus"

    __str__ = str.__str__


XAmzTargetGetSessionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetSessionStatus | str, open_enum_validator(XAmzTargetGetSessionStatus)
]
