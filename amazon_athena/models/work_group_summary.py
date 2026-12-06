from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .engine_version import EngineVersion, EngineVersionDict
from .enums.state_work_group_summary import StateWorkGroupSummaryOrStr


class WorkGroupSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the workgroup."""

    state: Optional[StateWorkGroupSummaryOrStr] = Field(default=UNSET, alias="State")
    """The state of the workgroup."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The workgroup description."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The workgroup creation date and time."""

    engine_version: Optional[EngineVersion] = Field(default=UNSET, alias="EngineVersion")
    identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterApplicationArn")
    """The ARN of the IAM Identity Center enabled application associated with the workgroup."""


class WorkGroupSummaryDict(TypedDict):
    name: NotRequired[str]
    state: NotRequired[StateWorkGroupSummaryOrStr]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    engine_version: NotRequired[EngineVersionDict]
    identity_center_application_arn: NotRequired[str]
