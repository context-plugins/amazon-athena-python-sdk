from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculation_result import CalculationResult, CalculationResultDict
from .calculation_statistics import CalculationStatistics, CalculationStatisticsDict
from .calculation_status import CalculationStatus, CalculationStatusDict


class GetCalculationExecutionResponse(SdkBaseModel):
    calculation_execution_id: Optional[str] = Field(default=UNSET, alias="CalculationExecutionId")
    """The calculation execution UUID."""

    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The session ID that the calculation ran in."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the calculation execution."""

    working_directory: Optional[str] = Field(default=UNSET, alias="WorkingDirectory")
    """The Amazon S3 location in which calculation results are stored."""

    status: Optional[CalculationStatus] = Field(default=UNSET, alias="Status")
    statistics: Optional[CalculationStatistics] = Field(default=UNSET, alias="Statistics")
    result: Optional[CalculationResult] = Field(default=UNSET, alias="Result")


class GetCalculationExecutionResponseDict(TypedDict):
    calculation_execution_id: NotRequired[str]
    session_id: NotRequired[str]
    description: NotRequired[str]
    working_directory: NotRequired[str]
    status: NotRequired[CalculationStatusDict]
    statistics: NotRequired[CalculationStatisticsDict]
    result: NotRequired[CalculationResultDict]
