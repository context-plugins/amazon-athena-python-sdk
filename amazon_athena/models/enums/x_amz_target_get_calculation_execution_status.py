from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCalculationExecutionStatus(str, Enum):
    AMAZON_ATHENA_GET_CALCULATION_EXECUTION_STATUS = "AmazonAthena.GetCalculationExecutionStatus"

    __str__ = str.__str__


XAmzTargetGetCalculationExecutionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetCalculationExecutionStatus | str, open_enum_validator(XAmzTargetGetCalculationExecutionStatus)
]
