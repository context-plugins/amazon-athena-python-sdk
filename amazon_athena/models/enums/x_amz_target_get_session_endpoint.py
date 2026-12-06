from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSessionEndpoint(str, Enum):
    AMAZON_ATHENA_GET_SESSION_ENDPOINT = "AmazonAthena.GetSessionEndpoint"

    __str__ = str.__str__


XAmzTargetGetSessionEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetGetSessionEndpoint | str, open_enum_validator(XAmzTargetGetSessionEndpoint)
]
