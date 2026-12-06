from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class CalculationStatus(SdkBaseModel):
    submission_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SubmissionDateTime")
    """The date and time the calculation was submitted for processing."""

    completion_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletionDateTime")
    """The date and time the calculation completed processing."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the calculation execution. A description of each state follows. CREATING - The calculation is in the
    process of being created. CREATED - The calculation has been created and is ready to run. QUEUED - The calculation
    has been queued for processing. RUNNING - The calculation is running. CANCELING - A request to cancel the
    calculation has been received and the system is working to stop it. CANCELED - The calculation is no longer running
    as the result of a cancel request. COMPLETED - The calculation has completed without error. FAILED - The calculation
    failed and is no longer running."""

    state_change_reason: Optional[str] = Field(default=UNSET, alias="StateChangeReason")
    """The reason for the calculation state change (for example, the calculation was canceled because the session was
    terminated)."""


class CalculationStatusDict(TypedDict):
    submission_date_time: NotRequired[RFC3339DateTime]
    completion_date_time: NotRequired[RFC3339DateTime]
    state: NotRequired[StateOrStr]
    state_change_reason: NotRequired[str]
