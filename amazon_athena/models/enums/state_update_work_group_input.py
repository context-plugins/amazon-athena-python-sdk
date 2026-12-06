from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateUpdateWorkGroupInput(str, Enum):
    """The workgroup state that will be updated for the given workgroup."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateUpdateWorkGroupInputOrStr: TypeAlias = Annotated[
    StateUpdateWorkGroupInput | str, open_enum_validator(StateUpdateWorkGroupInput)
]
