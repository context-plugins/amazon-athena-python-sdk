from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .work_group import WorkGroup, WorkGroupDict


class GetWorkGroupOutput(SdkBaseModel):
    work_group: Optional[WorkGroup] = Field(default=UNSET, alias="WorkGroup")


class GetWorkGroupOutputDict(TypedDict):
    work_group: NotRequired[WorkGroupDict]
