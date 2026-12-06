from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartCalculationExecution(str, Enum):
    AMAZON_ATHENA_START_CALCULATION_EXECUTION = "AmazonAthena.StartCalculationExecution"

    __str__ = str.__str__


XAmzTargetStartCalculationExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartCalculationExecution | str, open_enum_validator(XAmzTargetStartCalculationExecution)
]
