from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .work_group_configuration import WorkGroupConfiguration, WorkGroupConfigurationDict


class CreateWorkGroupInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The workgroup name."""

    configuration: Optional[WorkGroupConfiguration] = Field(default=UNSET, alias="Configuration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The workgroup description."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of comma separated tags to add to the workgroup that is created."""


class CreateWorkGroupInputDict(TypedDict):
    name: str
    configuration: NotRequired[WorkGroupConfigurationDict]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
