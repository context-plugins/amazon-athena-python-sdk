from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPreparedStatement(str, Enum):
    AMAZON_ATHENA_GET_PREPARED_STATEMENT = "AmazonAthena.GetPreparedStatement"

    __str__ = str.__str__


XAmzTargetGetPreparedStatementOrStr: TypeAlias = Annotated[
    XAmzTargetGetPreparedStatement | str, open_enum_validator(XAmzTargetGetPreparedStatement)
]
