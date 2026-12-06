from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalculationStatistics(SdkBaseModel):
    dpu_execution_in_millis: Optional[int] = Field(default=UNSET, alias="DpuExecutionInMillis")
    """The data processing unit execution time in milliseconds for the calculation."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The progress of the calculation."""


class CalculationStatisticsDict(TypedDict):
    dpu_execution_in_millis: NotRequired[int]
    progress: NotRequired[str]
