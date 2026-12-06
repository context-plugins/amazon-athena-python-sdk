from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_allocation import CapacityAllocation, CapacityAllocationDict
from .enums.status_capacity_reservation import StatusCapacityReservationOrStr


class CapacityReservation(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the capacity reservation."""

    status: StatusCapacityReservationOrStr = Field(alias="Status")
    """The status of the capacity reservation."""

    target_dpus: int = Field(alias="TargetDpus")
    """The number of data processing units requested."""

    allocated_dpus: int = Field(alias="AllocatedDpus")
    """The number of data processing units currently allocated."""

    last_allocation: Optional[CapacityAllocation] = Field(default=UNSET, alias="LastAllocation")
    last_successful_allocation_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LastSuccessfulAllocationTime"
    )
    """The time of the most recent capacity allocation that succeeded."""

    creation_time: RFC3339DateTime = Field(alias="CreationTime")
    """The time in UTC epoch millis when the capacity reservation was created."""


class CapacityReservationDict(TypedDict):
    name: str
    status: StatusCapacityReservationOrStr
    target_dpus: int
    allocated_dpus: int
    last_allocation: NotRequired[CapacityAllocationDict]
    last_successful_allocation_time: NotRequired[RFC3339DateTime]
    creation_time: RFC3339DateTime
