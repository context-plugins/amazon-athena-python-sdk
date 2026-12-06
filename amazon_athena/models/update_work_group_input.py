from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_update_work_group_input import StateUpdateWorkGroupInputOrStr
from .work_group_configuration_updates import WorkGroupConfigurationUpdates, WorkGroupConfigurationUpdatesDict


class UpdateWorkGroupInput(SdkBaseModel):
    work_group: str = Field(alias="WorkGroup")
    """The specified workgroup that will be updated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The workgroup description."""

    configuration_updates: Optional[WorkGroupConfigurationUpdates] = Field(default=UNSET, alias="ConfigurationUpdates")
    state: Optional[StateUpdateWorkGroupInputOrStr] = Field(default=UNSET, alias="State")
    """The workgroup state that will be updated for the given workgroup."""


class UpdateWorkGroupInputDict(TypedDict):
    work_group: str
    description: NotRequired[str]
    configuration_updates: NotRequired[WorkGroupConfigurationUpdatesDict]
    state: NotRequired[StateUpdateWorkGroupInputOrStr]
