from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteNamedQuery(str, Enum):
    AMAZON_ATHENA_DELETE_NAMED_QUERY = "AmazonAthena.DeleteNamedQuery"

    __str__ = str.__str__


XAmzTargetDeleteNamedQueryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteNamedQuery | str, open_enum_validator(XAmzTargetDeleteNamedQuery)
]
