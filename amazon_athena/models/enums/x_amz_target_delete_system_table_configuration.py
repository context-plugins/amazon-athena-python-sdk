from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSystemTableConfiguration(str, Enum):
    AMAZON_ATHENA_DELETE_SYSTEM_TABLE_CONFIGURATION = "AmazonAthena.DeleteSystemTableConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteSystemTableConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSystemTableConfiguration | str, open_enum_validator(XAmzTargetDeleteSystemTableConfiguration)
]
