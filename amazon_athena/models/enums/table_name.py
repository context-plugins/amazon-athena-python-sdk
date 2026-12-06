from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableName(str, Enum):
    """The system table configuration that was created. Always ALL."""

    ALL = "ALL"

    __str__ = str.__str__


TableNameOrStr: TypeAlias = Annotated[TableName | str, open_enum_validator(TableName)]
