from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartQueryExecution(str, Enum):
    AMAZON_ATHENA_START_QUERY_EXECUTION = "AmazonAthena.StartQueryExecution"

    __str__ = str.__str__


XAmzTargetStartQueryExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartQueryExecution | str, open_enum_validator(XAmzTargetStartQueryExecution)
]
