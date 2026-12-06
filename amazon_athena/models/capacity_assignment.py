from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityAssignment(SdkBaseModel):
    work_group_names: Optional[list[str]] = Field(default=UNSET, alias="WorkGroupNames")
    """The list of workgroup names for the capacity assignment."""


class CapacityAssignmentDict(TypedDict):
    work_group_names: NotRequired[list[str]]
