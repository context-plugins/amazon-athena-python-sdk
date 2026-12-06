from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCalculationExecutions(str, Enum):
    AMAZON_ATHENA_LIST_CALCULATION_EXECUTIONS = "AmazonAthena.ListCalculationExecutions"

    __str__ = str.__str__


XAmzTargetListCalculationExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListCalculationExecutions | str, open_enum_validator(XAmzTargetListCalculationExecutions)
]
