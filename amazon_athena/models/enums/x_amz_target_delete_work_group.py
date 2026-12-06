from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWorkGroup(str, Enum):
    AMAZON_ATHENA_DELETE_WORK_GROUP = "AmazonAthena.DeleteWorkGroup"

    __str__ = str.__str__


XAmzTargetDeleteWorkGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWorkGroup | str, open_enum_validator(XAmzTargetDeleteWorkGroup)
]
