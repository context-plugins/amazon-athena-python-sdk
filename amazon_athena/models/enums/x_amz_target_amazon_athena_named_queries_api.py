from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaNamedQueriesApi(str, Enum):
    AMAZON_ATHENA_BATCH_GET_NAMED_QUERY = "AmazonAthena.BatchGetNamedQuery"

    __str__ = str.__str__


XAmzTargetAmazonAthenaNamedQueriesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaNamedQueriesApi | str, open_enum_validator(XAmzTargetAmazonAthenaNamedQueriesApi)
]
