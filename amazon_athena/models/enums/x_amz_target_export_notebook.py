from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportNotebook(str, Enum):
    AMAZON_ATHENA_EXPORT_NOTEBOOK = "AmazonAthena.ExportNotebook"

    __str__ = str.__str__


XAmzTargetExportNotebookOrStr: TypeAlias = Annotated[
    XAmzTargetExportNotebook | str, open_enum_validator(XAmzTargetExportNotebook)
]
