from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPreparedStatements(str, Enum):
    AMAZON_ATHENA_LIST_PREPARED_STATEMENTS = "AmazonAthena.ListPreparedStatements"

    __str__ = str.__str__


XAmzTargetListPreparedStatementsOrStr: TypeAlias = Annotated[
    XAmzTargetListPreparedStatements | str, open_enum_validator(XAmzTargetListPreparedStatements)
]
