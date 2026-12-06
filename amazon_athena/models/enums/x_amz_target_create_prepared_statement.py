from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePreparedStatement(str, Enum):
    AMAZON_ATHENA_CREATE_PREPARED_STATEMENT = "AmazonAthena.CreatePreparedStatement"

    __str__ = str.__str__


XAmzTargetCreatePreparedStatementOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePreparedStatement | str, open_enum_validator(XAmzTargetCreatePreparedStatement)
]
