from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopCalculationExecutionRequest(SdkBaseModel):
    calculation_execution_id: str = Field(alias="CalculationExecutionId")
    """The calculation execution UUID."""


class StopCalculationExecutionRequestDict(TypedDict):
    calculation_execution_id: str
