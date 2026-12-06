from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelCapacityReservationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the capacity reservation to cancel."""


class CancelCapacityReservationInputDict(TypedDict):
    name: str
