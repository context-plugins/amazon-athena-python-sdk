from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_assignment import CapacityAssignment, CapacityAssignmentDict


class CapacityAssignmentConfiguration(SdkBaseModel):
    capacity_reservation_name: Optional[str] = Field(default=UNSET, alias="CapacityReservationName")
    """The name of the reservation that the capacity assignment configuration is for."""

    capacity_assignments: Optional[list[CapacityAssignment]] = Field(default=UNSET, alias="CapacityAssignments")
    """The list of assignments that make up the capacity assignment configuration."""


class CapacityAssignmentConfigurationDict(TypedDict):
    capacity_reservation_name: NotRequired[str]
    capacity_assignments: NotRequired[list[CapacityAssignmentDict]]
