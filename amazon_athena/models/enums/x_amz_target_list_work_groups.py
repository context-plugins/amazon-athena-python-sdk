from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWorkGroups(str, Enum):
    AMAZON_ATHENA_LIST_WORK_GROUPS = "AmazonAthena.ListWorkGroups"

    __str__ = str.__str__


XAmzTargetListWorkGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListWorkGroups | str, open_enum_validator(XAmzTargetListWorkGroups)
]
