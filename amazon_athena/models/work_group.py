from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_athena_work_groups_api import StateAmazonAthenaWorkGroupsApiOrStr
from .work_group_configuration import WorkGroupConfiguration, WorkGroupConfigurationDict


class WorkGroup(SdkBaseModel):
    name: str = Field(alias="Name")
    """The workgroup name."""

    state: Optional[StateAmazonAthenaWorkGroupsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the workgroup: ENABLED or DISABLED."""

    configuration: Optional[WorkGroupConfiguration] = Field(default=UNSET, alias="Configuration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The workgroup description."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The date and time the workgroup was created."""

    identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterApplicationArn")
    """The ARN of the IAM Identity Center enabled application associated with the workgroup."""


class WorkGroupDict(TypedDict):
    name: str
    state: NotRequired[StateAmazonAthenaWorkGroupsApiOrStr]
    configuration: NotRequired[WorkGroupConfigurationDict]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    identity_center_application_arn: NotRequired[str]
