from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePreparedStatement(str, Enum):
    AMAZON_ATHENA_DELETE_PREPARED_STATEMENT = "AmazonAthena.DeletePreparedStatement"

    __str__ = str.__str__


XAmzTargetDeletePreparedStatementOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePreparedStatement | str, open_enum_validator(XAmzTargetDeletePreparedStatement)
]
