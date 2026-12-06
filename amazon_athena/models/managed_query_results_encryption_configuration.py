from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ManagedQueryResultsEncryptionConfiguration(SdkBaseModel):
    kms_key: str = Field(alias="KmsKey")
    """The ARN of an KMS key for encrypting managed query results."""


class ManagedQueryResultsEncryptionConfigurationDict(TypedDict):
    kms_key: str
