from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentityCenterConfiguration(SdkBaseModel):
    enable_identity_center: Optional[bool] = Field(default=UNSET, alias="EnableIdentityCenter")
    """Specifies whether the workgroup is IAM Identity Center supported."""

    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterInstanceArn")
    """The IAM Identity Center instance ARN that the workgroup associates to."""


class IdentityCenterConfigurationDict(TypedDict):
    enable_identity_center: NotRequired[bool]
    identity_center_instance_arn: NotRequired[str]
