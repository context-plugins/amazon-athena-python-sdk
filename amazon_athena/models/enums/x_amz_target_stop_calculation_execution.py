from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopCalculationExecution(str, Enum):
    AMAZON_ATHENA_STOP_CALCULATION_EXECUTION = "AmazonAthena.StopCalculationExecution"

    __str__ = str.__str__


XAmzTargetStopCalculationExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStopCalculationExecution | str, open_enum_validator(XAmzTargetStopCalculationExecution)
]
