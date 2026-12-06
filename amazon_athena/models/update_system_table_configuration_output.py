from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.table_name_variant_socfvb import TableNameVariantSocfvbOrStr


class UpdateSystemTableConfigurationOutput(SdkBaseModel):
    table_name: Optional[TableNameVariantSocfvbOrStr] = Field(default=UNSET, alias="TableName")
    """The system table configuration. Always ALL."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key used for encrypting the system
    table data."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time the system table configuration was created."""

    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedAt")
    """The date and time the system table configuration was last modified."""


class UpdateSystemTableConfigurationOutputDict(TypedDict):
    table_name: NotRequired[TableNameVariantSocfvbOrStr]
    kms_key_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_modified_at: NotRequired[RFC3339DateTime]
