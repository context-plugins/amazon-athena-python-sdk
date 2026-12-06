from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaPreparedStatementsApi(str, Enum):
    AMAZON_ATHENA_BATCH_GET_PREPARED_STATEMENT = "AmazonAthena.BatchGetPreparedStatement"

    __str__ = str.__str__


XAmzTargetAmazonAthenaPreparedStatementsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaPreparedStatementsApi | str, open_enum_validator(XAmzTargetAmazonAthenaPreparedStatementsApi)
]
