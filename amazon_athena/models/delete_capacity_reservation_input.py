from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCapacityReservationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the capacity reservation to delete."""


class DeleteCapacityReservationInputDict(TypedDict):
    name: str
