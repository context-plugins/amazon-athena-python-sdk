from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDataCatalog(str, Enum):
    AMAZON_ATHENA_DELETE_DATA_CATALOG = "AmazonAthena.DeleteDataCatalog"

    __str__ = str.__str__


XAmzTargetDeleteDataCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDataCatalog | str, open_enum_validator(XAmzTargetDeleteDataCatalog)
]
