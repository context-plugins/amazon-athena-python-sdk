from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNotebookSessions(str, Enum):
    AMAZON_ATHENA_LIST_NOTEBOOK_SESSIONS = "AmazonAthena.ListNotebookSessions"

    __str__ = str.__str__


XAmzTargetListNotebookSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListNotebookSessions | str, open_enum_validator(XAmzTargetListNotebookSessions)
]
