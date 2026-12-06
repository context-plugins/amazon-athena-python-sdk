from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateSystemTableConfigurationInput(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the system table configuration is idempotent
    (executes only once). If another CreateSystemTableConfiguration request is received with the same client token but
    different parameters, the request fails with an InvalidRequestException."""

    table_name: Literal["ALL"] = Field(default="ALL", alias="TableName")
    """The system table configuration to create. The only accepted value is ALL, the reserved keyword that enables all
    system tables for the account."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key to use for encrypting the system
    table data."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to add to the system table configuration."""


class CreateSystemTableConfigurationInputDict(TypedDict):
    client_request_token: NotRequired[str]
    table_name: Literal["ALL"]
    kms_key_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
