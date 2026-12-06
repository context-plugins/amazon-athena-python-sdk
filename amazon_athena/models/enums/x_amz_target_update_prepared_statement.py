from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePreparedStatement(str, Enum):
    AMAZON_ATHENA_UPDATE_PREPARED_STATEMENT = "AmazonAthena.UpdatePreparedStatement"

    __str__ = str.__str__


XAmzTargetUpdatePreparedStatementOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePreparedStatement | str, open_enum_validator(XAmzTargetUpdatePreparedStatement)
]
