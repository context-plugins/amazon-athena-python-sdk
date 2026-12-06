from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetWorkGroup(str, Enum):
    AMAZON_ATHENA_GET_WORK_GROUP = "AmazonAthena.GetWorkGroup"

    __str__ = str.__str__


XAmzTargetGetWorkGroupOrStr: TypeAlias = Annotated[
    XAmzTargetGetWorkGroup | str, open_enum_validator(XAmzTargetGetWorkGroup)
]
