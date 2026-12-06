from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaDataCatalogsApi(str, Enum):
    AMAZON_ATHENA_CREATE_DATA_CATALOG = "AmazonAthena.CreateDataCatalog"

    __str__ = str.__str__


XAmzTargetAmazonAthenaDataCatalogsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaDataCatalogsApi | str, open_enum_validator(XAmzTargetAmazonAthenaDataCatalogsApi)
]
