from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateWorkGroupSummary(str, Enum):
    """The state of the workgroup."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateWorkGroupSummaryOrStr: TypeAlias = Annotated[
    StateWorkGroupSummary | str, open_enum_validator(StateWorkGroupSummary)
]
