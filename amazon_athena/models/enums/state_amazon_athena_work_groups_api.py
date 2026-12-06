from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonAthenaWorkGroupsApi(str, Enum):
    """The state of the workgroup: ENABLED or DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateAmazonAthenaWorkGroupsApiOrStr: TypeAlias = Annotated[
    StateAmazonAthenaWorkGroupsApi | str, open_enum_validator(StateAmazonAthenaWorkGroupsApi)
]
