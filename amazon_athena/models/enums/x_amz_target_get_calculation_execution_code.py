from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCalculationExecutionCode(str, Enum):
    AMAZON_ATHENA_GET_CALCULATION_EXECUTION_CODE = "AmazonAthena.GetCalculationExecutionCode"

    __str__ = str.__str__


XAmzTargetGetCalculationExecutionCodeOrStr: TypeAlias = Annotated[
    XAmzTargetGetCalculationExecutionCode | str, open_enum_validator(XAmzTargetGetCalculationExecutionCode)
]
