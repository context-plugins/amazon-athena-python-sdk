from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetQueryResults(str, Enum):
    AMAZON_ATHENA_GET_QUERY_RESULTS = "AmazonAthena.GetQueryResults"

    __str__ = str.__str__


XAmzTargetGetQueryResultsOrStr: TypeAlias = Annotated[
    XAmzTargetGetQueryResults | str, open_enum_validator(XAmzTargetGetQueryResults)
]
