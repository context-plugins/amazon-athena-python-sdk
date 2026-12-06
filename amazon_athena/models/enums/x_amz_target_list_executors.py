from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExecutors(str, Enum):
    AMAZON_ATHENA_LIST_EXECUTORS = "AmazonAthena.ListExecutors"

    __str__ = str.__str__


XAmzTargetListExecutorsOrStr: TypeAlias = Annotated[
    XAmzTargetListExecutors | str, open_enum_validator(XAmzTargetListExecutors)
]
