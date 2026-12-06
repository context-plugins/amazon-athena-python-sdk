from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableNameVariantSocfvb(str, Enum):
    """The system table configuration. Always ALL."""

    ALL = "ALL"

    __str__ = str.__str__


TableNameVariantSocfvbOrStr: TypeAlias = Annotated[
    TableNameVariantSocfvb | str, open_enum_validator(TableNameVariantSocfvb)
]
