from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSessions(str, Enum):
    AMAZON_ATHENA_LIST_SESSIONS = "AmazonAthena.ListSessions"

    __str__ = str.__str__


XAmzTargetListSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListSessions | str, open_enum_validator(XAmzTargetListSessions)
]
