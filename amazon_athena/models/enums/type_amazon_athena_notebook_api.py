from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonAthenaNotebookApi(str, Enum):
    """The type of notebook. Currently, the only valid type is IPYNB."""

    IPYNB = "IPYNB"

    __str__ = str.__str__


TypeAmazonAthenaNotebookApiOrStr: TypeAlias = Annotated[
    TypeAmazonAthenaNotebookApi | str, open_enum_validator(TypeAmazonAthenaNotebookApi)
]
