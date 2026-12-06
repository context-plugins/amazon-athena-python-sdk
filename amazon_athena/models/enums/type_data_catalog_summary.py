from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDataCatalogSummary(str, Enum):
    """The data catalog type."""

    LAMBDA = "LAMBDA"
    GLUE = "GLUE"
    HIVE = "HIVE"
    FEDERATED = "FEDERATED"

    __str__ = str.__str__


TypeDataCatalogSummaryOrStr: TypeAlias = Annotated[
    TypeDataCatalogSummary | str, open_enum_validator(TypeDataCatalogSummary)
]
