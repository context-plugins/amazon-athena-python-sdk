from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaTableMetadataApi(str, Enum):
    AMAZON_ATHENA_GET_TABLE_METADATA = "AmazonAthena.GetTableMetadata"

    __str__ = str.__str__


XAmzTargetAmazonAthenaTableMetadataApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaTableMetadataApi | str, open_enum_validator(XAmzTargetAmazonAthenaTableMetadataApi)
]
