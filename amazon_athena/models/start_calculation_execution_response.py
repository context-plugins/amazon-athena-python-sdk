from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_hvjxbm import StateVariantHvjxbmOrStr


class StartCalculationExecutionResponse(SdkBaseModel):
    calculation_execution_id: Optional[str] = Field(default=UNSET, alias="CalculationExecutionId")
    """The calculation execution UUID."""

    state: Optional[StateVariantHvjxbmOrStr] = Field(default=UNSET, alias="State")
    """CREATING - The calculation is in the process of being created. CREATED - The calculation has been created and is
    ready to run. QUEUED - The calculation has been queued for processing. RUNNING - The calculation is running.
    CANCELING - A request to cancel the calculation has been received and the system is working to stop it. CANCELED -
    The calculation is no longer running as the result of a cancel request. COMPLETED - The calculation has completed
    without error. FAILED - The calculation failed and is no longer running."""


class StartCalculationExecutionResponseDict(TypedDict):
    calculation_execution_id: NotRequired[str]
    state: NotRequired[StateVariantHvjxbmOrStr]
