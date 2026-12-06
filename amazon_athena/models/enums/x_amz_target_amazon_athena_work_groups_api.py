from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaWorkGroupsApi(str, Enum):
    AMAZON_ATHENA_CREATE_WORK_GROUP = "AmazonAthena.CreateWorkGroup"

    __str__ = str.__str__


XAmzTargetAmazonAthenaWorkGroupsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaWorkGroupsApi | str, open_enum_validator(XAmzTargetAmazonAthenaWorkGroupsApi)
]
