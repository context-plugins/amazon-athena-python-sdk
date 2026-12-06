from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationDpuSizes(str, Enum):
    AMAZON_ATHENA_LIST_APPLICATION_DPU_SIZES = "AmazonAthena.ListApplicationDPUSizes"

    __str__ = str.__str__


XAmzTargetListApplicationDpuSizesOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationDpuSizes | str, open_enum_validator(XAmzTargetListApplicationDpuSizes)
]
