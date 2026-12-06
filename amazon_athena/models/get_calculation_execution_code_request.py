from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCalculationExecutionCodeRequest(SdkBaseModel):
    calculation_execution_id: str = Field(alias="CalculationExecutionId")
    """The calculation execution UUID."""


class GetCalculationExecutionCodeRequestDict(TypedDict):
    calculation_execution_id: str
