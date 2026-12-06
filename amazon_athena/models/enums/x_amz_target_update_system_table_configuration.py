from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSystemTableConfiguration(str, Enum):
    AMAZON_ATHENA_UPDATE_SYSTEM_TABLE_CONFIGURATION = "AmazonAthena.UpdateSystemTableConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateSystemTableConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSystemTableConfiguration | str, open_enum_validator(XAmzTargetUpdateSystemTableConfiguration)
]
