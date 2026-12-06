from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculation_status import CalculationStatus, CalculationStatusDict


class CalculationSummary(SdkBaseModel):
    calculation_execution_id: Optional[str] = Field(default=UNSET, alias="CalculationExecutionId")
    """The calculation execution UUID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the calculation."""

    status: Optional[CalculationStatus] = Field(default=UNSET, alias="Status")


class CalculationSummaryDict(TypedDict):
    calculation_execution_id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[CalculationStatusDict]
