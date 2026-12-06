from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEngineVersions(str, Enum):
    AMAZON_ATHENA_LIST_ENGINE_VERSIONS = "AmazonAthena.ListEngineVersions"

    __str__ = str.__str__


XAmzTargetListEngineVersionsOrStr: TypeAlias = Annotated[
    XAmzTargetListEngineVersions | str, open_enum_validator(XAmzTargetListEngineVersions)
]
