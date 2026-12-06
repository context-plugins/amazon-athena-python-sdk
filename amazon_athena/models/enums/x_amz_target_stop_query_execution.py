from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopQueryExecution(str, Enum):
    AMAZON_ATHENA_STOP_QUERY_EXECUTION = "AmazonAthena.StopQueryExecution"

    __str__ = str.__str__


XAmzTargetStopQueryExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStopQueryExecution | str, open_enum_validator(XAmzTargetStopQueryExecution)
]
