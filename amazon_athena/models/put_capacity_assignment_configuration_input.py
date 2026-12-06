from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .capacity_assignment import CapacityAssignment, CapacityAssignmentDict


class PutCapacityAssignmentConfigurationInput(SdkBaseModel):
    capacity_reservation_name: str = Field(alias="CapacityReservationName")
    """The name of the capacity reservation to put a capacity assignment configuration for."""

    capacity_assignments: list[CapacityAssignment] = Field(alias="CapacityAssignments")
    """The list of assignments for the capacity assignment configuration."""


class PutCapacityAssignmentConfigurationInputDict(TypedDict):
    capacity_reservation_name: str
    capacity_assignments: list[CapacityAssignmentDict]
