from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePresignedNotebookUrl(str, Enum):
    AMAZON_ATHENA_CREATE_PRESIGNED_NOTEBOOK_URL = "AmazonAthena.CreatePresignedNotebookUrl"

    __str__ = str.__str__


XAmzTargetCreatePresignedNotebookUrlOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePresignedNotebookUrl | str, open_enum_validator(XAmzTargetCreatePresignedNotebookUrl)
]
