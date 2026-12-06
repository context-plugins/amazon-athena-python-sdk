from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetQueryRuntimeStatistics(str, Enum):
    AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS = "AmazonAthena.GetQueryRuntimeStatistics"

    __str__ = str.__str__


XAmzTargetGetQueryRuntimeStatisticsOrStr: TypeAlias = Annotated[
    XAmzTargetGetQueryRuntimeStatistics | str, open_enum_validator(XAmzTargetGetQueryRuntimeStatistics)
]
