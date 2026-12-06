from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .capacity_reservation import CapacityReservation, CapacityReservationDict


class GetCapacityReservationOutput(SdkBaseModel):
    capacity_reservation: CapacityReservation = Field(alias="CapacityReservation")


class GetCapacityReservationOutputDict(TypedDict):
    capacity_reservation: CapacityReservationDict
