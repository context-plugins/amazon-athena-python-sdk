from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Nullable(str, Enum):
    """Unsupported constraint. This value always shows as UNKNOWN."""

    NOT_NULL = "NOT_NULL"
    NULLABLE = "NULLABLE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


NullableOrStr: TypeAlias = Annotated[Nullable | str, open_enum_validator(Nullable)]
