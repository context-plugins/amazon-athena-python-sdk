from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTableMetadata(str, Enum):
    AMAZON_ATHENA_LIST_TABLE_METADATA = "AmazonAthena.ListTableMetadata"

    __str__ = str.__str__


XAmzTargetListTableMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetListTableMetadata | str, open_enum_validator(XAmzTargetListTableMetadata)
]
