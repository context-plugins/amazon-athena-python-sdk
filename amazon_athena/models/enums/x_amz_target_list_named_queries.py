from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNamedQueries(str, Enum):
    AMAZON_ATHENA_LIST_NAMED_QUERIES = "AmazonAthena.ListNamedQueries"

    __str__ = str.__str__


XAmzTargetListNamedQueriesOrStr: TypeAlias = Annotated[
    XAmzTargetListNamedQueries | str, open_enum_validator(XAmzTargetListNamedQueries)
]
