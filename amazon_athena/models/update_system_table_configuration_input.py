from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSystemTableConfigurationInput(SdkBaseModel):
    table_name: Literal["ALL"] = Field(default="ALL", alias="TableName")
    """The system table configuration to update. The only accepted value is ALL."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key to use for encrypting the system
    table data. The encryption key is immutable while the system table exists, so a change takes effect only after the
    table has been deleted."""


class UpdateSystemTableConfigurationInputDict(TypedDict):
    table_name: Literal["ALL"]
    kms_key_arn: NotRequired[str]
