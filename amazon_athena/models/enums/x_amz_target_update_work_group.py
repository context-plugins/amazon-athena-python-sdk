from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateWorkGroup(str, Enum):
    AMAZON_ATHENA_UPDATE_WORK_GROUP = "AmazonAthena.UpdateWorkGroup"

    __str__ = str.__str__


XAmzTargetUpdateWorkGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateWorkGroup | str, open_enum_validator(XAmzTargetUpdateWorkGroup)
]
