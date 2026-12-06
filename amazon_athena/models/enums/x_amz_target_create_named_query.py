from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateNamedQuery(str, Enum):
    AMAZON_ATHENA_CREATE_NAMED_QUERY = "AmazonAthena.CreateNamedQuery"

    __str__ = str.__str__


XAmzTargetCreateNamedQueryOrStr: TypeAlias = Annotated[
    XAmzTargetCreateNamedQuery | str, open_enum_validator(XAmzTargetCreateNamedQuery)
]
