from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDataCatalog(str, Enum):
    AMAZON_ATHENA_GET_DATA_CATALOG = "AmazonAthena.GetDataCatalog"

    __str__ = str.__str__


XAmzTargetGetDataCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetGetDataCatalog | str, open_enum_validator(XAmzTargetGetDataCatalog)
]
