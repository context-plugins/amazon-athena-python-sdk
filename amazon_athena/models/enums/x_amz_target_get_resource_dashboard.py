from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourceDashboard(str, Enum):
    AMAZON_ATHENA_GET_RESOURCE_DASHBOARD = "AmazonAthena.GetResourceDashboard"

    __str__ = str.__str__


XAmzTargetGetResourceDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourceDashboard | str, open_enum_validator(XAmzTargetGetResourceDashboard)
]
