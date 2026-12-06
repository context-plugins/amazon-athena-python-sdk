from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3LoggingConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Enables S3 log delivery."""

    kms_key: Optional[str] = Field(default=UNSET, alias="KmsKey")
    """The KMS key ARN to encrypt the logs published to the given Amazon S3 destination."""

    log_location: Optional[str] = Field(default=UNSET, alias="LogLocation")
    """The Amazon S3 destination URI for log publishing."""


class S3LoggingConfigurationDict(TypedDict):
    enabled: bool
    kms_key: NotRequired[str]
    log_location: NotRequired[str]
