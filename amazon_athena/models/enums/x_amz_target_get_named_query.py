from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetNamedQuery(str, Enum):
    AMAZON_ATHENA_GET_NAMED_QUERY = "AmazonAthena.GetNamedQuery"

    __str__ = str.__str__


XAmzTargetGetNamedQueryOrStr: TypeAlias = Annotated[
    XAmzTargetGetNamedQuery | str, open_enum_validator(XAmzTargetGetNamedQuery)
]
