from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNotebookMetadata(str, Enum):
    AMAZON_ATHENA_UPDATE_NOTEBOOK_METADATA = "AmazonAthena.UpdateNotebookMetadata"

    __str__ = str.__str__


XAmzTargetUpdateNotebookMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNotebookMetadata | str, open_enum_validator(XAmzTargetUpdateNotebookMetadata)
]
