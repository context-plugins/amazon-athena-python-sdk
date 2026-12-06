from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetWorkGroupInput(SdkBaseModel):
    work_group: str = Field(alias="WorkGroup")
    """The name of the workgroup."""


class GetWorkGroupInputDict(TypedDict):
    work_group: str
