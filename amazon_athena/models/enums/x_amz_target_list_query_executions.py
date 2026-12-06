from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListQueryExecutions(str, Enum):
    AMAZON_ATHENA_LIST_QUERY_EXECUTIONS = "AmazonAthena.ListQueryExecutions"

    __str__ = str.__str__


XAmzTargetListQueryExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListQueryExecutions | str, open_enum_validator(XAmzTargetListQueryExecutions)
]
