from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaSystemTableConfigurationApi(str, Enum):
    AMAZON_ATHENA_CREATE_SYSTEM_TABLE_CONFIGURATION = "AmazonAthena.CreateSystemTableConfiguration"

    __str__ = str.__str__


XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaSystemTableConfigurationApi | str,
    open_enum_validator(XAmzTargetAmazonAthenaSystemTableConfigurationApi),
]
