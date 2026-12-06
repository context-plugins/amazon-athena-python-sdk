from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportNotebook(str, Enum):
    AMAZON_ATHENA_IMPORT_NOTEBOOK = "AmazonAthena.ImportNotebook"

    __str__ = str.__str__


XAmzTargetImportNotebookOrStr: TypeAlias = Annotated[
    XAmzTargetImportNotebook | str, open_enum_validator(XAmzTargetImportNotebook)
]
