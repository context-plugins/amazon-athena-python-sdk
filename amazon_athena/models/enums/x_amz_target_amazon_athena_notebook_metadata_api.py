from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaNotebookMetadataApi(str, Enum):
    AMAZON_ATHENA_GET_NOTEBOOK_METADATA = "AmazonAthena.GetNotebookMetadata"

    __str__ = str.__str__


XAmzTargetAmazonAthenaNotebookMetadataApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaNotebookMetadataApi | str, open_enum_validator(XAmzTargetAmazonAthenaNotebookMetadataApi)
]
