from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class CapacityAllocation(SdkBaseModel):
    status: StatusOrStr = Field(alias="Status")
    """The status of the capacity allocation."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message of the capacity allocation."""

    request_time: RFC3339DateTime = Field(alias="RequestTime")
    """The time when the capacity allocation was requested."""

    request_completion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RequestCompletionTime")
    """The time when the capacity allocation request was completed."""


class CapacityAllocationDict(TypedDict):
    status: StatusOrStr
    status_message: NotRequired[str]
    request_time: RFC3339DateTime
    request_completion_time: NotRequired[RFC3339DateTime]
