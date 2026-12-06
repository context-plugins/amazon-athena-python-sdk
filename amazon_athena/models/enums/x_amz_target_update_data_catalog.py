from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDataCatalog(str, Enum):
    AMAZON_ATHENA_UPDATE_DATA_CATALOG = "AmazonAthena.UpdateDataCatalog"

    __str__ = str.__str__


XAmzTargetUpdateDataCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDataCatalog | str, open_enum_validator(XAmzTargetUpdateDataCatalog)
]
