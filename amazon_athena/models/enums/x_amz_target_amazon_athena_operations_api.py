from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaOperationsApi(str, Enum):
    AMAZON_ATHENA_TERMINATE_SESSION = "AmazonAthena.TerminateSession"

    __str__ = str.__str__


XAmzTargetAmazonAthenaOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaOperationsApi | str, open_enum_validator(XAmzTargetAmazonAthenaOperationsApi)
]
