from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNotebookMetadata(str, Enum):
    AMAZON_ATHENA_LIST_NOTEBOOK_METADATA = "AmazonAthena.ListNotebookMetadata"

    __str__ = str.__str__


XAmzTargetListNotebookMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetListNotebookMetadata | str, open_enum_validator(XAmzTargetListNotebookMetadata)
]
