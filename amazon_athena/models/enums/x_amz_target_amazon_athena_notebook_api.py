from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaNotebookApi(str, Enum):
    AMAZON_ATHENA_CREATE_NOTEBOOK = "AmazonAthena.CreateNotebook"

    __str__ = str.__str__


XAmzTargetAmazonAthenaNotebookApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaNotebookApi | str, open_enum_validator(XAmzTargetAmazonAthenaNotebookApi)
]
