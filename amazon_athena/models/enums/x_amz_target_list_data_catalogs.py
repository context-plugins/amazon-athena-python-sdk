from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDataCatalogs(str, Enum):
    AMAZON_ATHENA_LIST_DATA_CATALOGS = "AmazonAthena.ListDataCatalogs"

    __str__ = str.__str__


XAmzTargetListDataCatalogsOrStr: TypeAlias = Annotated[
    XAmzTargetListDataCatalogs | str, open_enum_validator(XAmzTargetListDataCatalogs)
]
