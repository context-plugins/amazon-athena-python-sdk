from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculation_statistics import CalculationStatistics, CalculationStatisticsDict
from .calculation_status import CalculationStatus, CalculationStatusDict


class GetCalculationExecutionStatusResponse(SdkBaseModel):
    status: Optional[CalculationStatus] = Field(default=UNSET, alias="Status")
    statistics: Optional[CalculationStatistics] = Field(default=UNSET, alias="Statistics")


class GetCalculationExecutionStatusResponseDict(TypedDict):
    status: NotRequired[CalculationStatusDict]
    statistics: NotRequired[CalculationStatisticsDict]
