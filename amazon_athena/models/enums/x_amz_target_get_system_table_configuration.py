from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSystemTableConfiguration(str, Enum):
    AMAZON_ATHENA_GET_SYSTEM_TABLE_CONFIGURATION = "AmazonAthena.GetSystemTableConfiguration"

    __str__ = str.__str__


XAmzTargetGetSystemTableConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetSystemTableConfiguration | str, open_enum_validator(XAmzTargetGetSystemTableConfiguration)
]
