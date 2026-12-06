from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerContentEncryptionConfiguration(SdkBaseModel):
    kms_key: str = Field(alias="KmsKey")
    """The customer managed KMS key that is used to encrypt the user's data stores in Athena."""


class CustomerContentEncryptionConfigurationDict(TypedDict):
    kms_key: str
