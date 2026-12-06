from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonAthenaTagsApi(str, Enum):
    AMAZON_ATHENA_LIST_TAGS_FOR_RESOURCE = "AmazonAthena.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAmazonAthenaTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonAthenaTagsApi | str, open_enum_validator(XAmzTargetAmazonAthenaTagsApi)
]
