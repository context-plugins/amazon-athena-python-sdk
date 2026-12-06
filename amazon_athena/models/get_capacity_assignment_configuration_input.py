from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCapacityAssignmentConfigurationInput(SdkBaseModel):
    capacity_reservation_name: str = Field(alias="CapacityReservationName")
    """The name of the capacity reservation to retrieve the capacity assignment configuration for."""


class GetCapacityAssignmentConfigurationInputDict(TypedDict):
    capacity_reservation_name: str
