from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDatabases(str, Enum):
    AMAZON_ATHENA_LIST_DATABASES = "AmazonAthena.ListDatabases"

    __str__ = str.__str__


XAmzTargetListDatabasesOrStr: TypeAlias = Annotated[
    XAmzTargetListDatabases | str, open_enum_validator(XAmzTargetListDatabases)
]
