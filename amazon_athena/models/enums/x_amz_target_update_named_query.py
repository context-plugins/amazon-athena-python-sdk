from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNamedQuery(str, Enum):
    AMAZON_ATHENA_UPDATE_NAMED_QUERY = "AmazonAthena.UpdateNamedQuery"

    __str__ = str.__str__


XAmzTargetUpdateNamedQueryOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNamedQuery | str, open_enum_validator(XAmzTargetUpdateNamedQuery)
]
