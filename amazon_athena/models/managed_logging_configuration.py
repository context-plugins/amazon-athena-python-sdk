from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedLoggingConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Enables mamanged log persistence."""

    kms_key: Optional[str] = Field(default=UNSET, alias="KmsKey")
    """The KMS key ARN to encrypt the logs stored in managed log persistence."""


class ManagedLoggingConfigurationDict(TypedDict):
    enabled: bool
    kms_key: NotRequired[str]
