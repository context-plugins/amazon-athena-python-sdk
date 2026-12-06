from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCapacityReservationInput(SdkBaseModel):
    target_dpus: int = Field(alias="TargetDpus")
    """The new number of requested data processing units."""

    name: str = Field(alias="Name")
    """The name of the capacity reservation."""


class UpdateCapacityReservationInputDict(TypedDict):
    target_dpus: int
    name: str
