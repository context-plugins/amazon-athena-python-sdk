from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateCapacityReservationInput(SdkBaseModel):
    target_dpus: int = Field(alias="TargetDpus")
    """The number of requested data processing units."""

    name: str = Field(alias="Name")
    """The name of the capacity reservation to create."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the capacity reservation."""


class CreateCapacityReservationInputDict(TypedDict):
    target_dpus: int
    name: str
    tags: NotRequired[list[TagModelDict]]
