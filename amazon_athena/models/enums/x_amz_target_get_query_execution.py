from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetQueryExecution(str, Enum):
    AMAZON_ATHENA_GET_QUERY_EXECUTION = "AmazonAthena.GetQueryExecution"

    __str__ = str.__str__


XAmzTargetGetQueryExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetGetQueryExecution | str, open_enum_validator(XAmzTargetGetQueryExecution)
]
