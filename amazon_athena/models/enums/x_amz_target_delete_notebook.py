from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteNotebook(str, Enum):
    AMAZON_ATHENA_DELETE_NOTEBOOK = "AmazonAthena.DeleteNotebook"

    __str__ = str.__str__


XAmzTargetDeleteNotebookOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteNotebook | str, open_enum_validator(XAmzTargetDeleteNotebook)
]
