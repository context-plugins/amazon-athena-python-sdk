from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaDatabasesApi(str, Enum):
    AMAZON_ATHENA_GET_DATABASE = "AmazonAthena.GetDatabase"

    __str__ = str.__str__


XAmzTargetAmazonAthenaDatabasesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaDatabasesApi | str, open_enum_validator(XAmzTargetAmazonAthenaDatabasesApi)
]
