from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaSessionApi(str, Enum):
    AMAZON_ATHENA_GET_SESSION = "AmazonAthena.GetSession"

    __str__ = str.__str__


XAmzTargetAmazonAthenaSessionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaSessionApi | str, open_enum_validator(XAmzTargetAmazonAthenaSessionApi)
]
