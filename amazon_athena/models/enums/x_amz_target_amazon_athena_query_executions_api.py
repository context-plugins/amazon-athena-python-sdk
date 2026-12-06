from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaQueryExecutionsApi(str, Enum):
    AMAZON_ATHENA_BATCH_GET_QUERY_EXECUTION = "AmazonAthena.BatchGetQueryExecution"

    __str__ = str.__str__


XAmzTargetAmazonAthenaQueryExecutionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaQueryExecutionsApi | str, open_enum_validator(XAmzTargetAmazonAthenaQueryExecutionsApi)
]
