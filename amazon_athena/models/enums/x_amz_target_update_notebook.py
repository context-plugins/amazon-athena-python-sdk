from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNotebook(str, Enum):
    AMAZON_ATHENA_UPDATE_NOTEBOOK = "AmazonAthena.UpdateNotebook"

    __str__ = str.__str__


XAmzTargetUpdateNotebookOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNotebook | str, open_enum_validator(XAmzTargetUpdateNotebook)
]
