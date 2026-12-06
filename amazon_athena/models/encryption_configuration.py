from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_option import EncryptionOptionOrStr


class EncryptionConfiguration(SdkBaseModel):
    encryption_option: EncryptionOptionOrStr = Field(alias="EncryptionOption")
    """Indicates whether Amazon S3 server-side encryption with Amazon S3-managed keys (SSE_S3), server-side encryption
    with KMS-managed keys (SSE_KMS), or client-side encryption with KMS-managed keys (CSE_KMS) is used. If a query runs
    in a workgroup and the workgroup overrides client-side settings, then the workgroup's setting for encryption is
    used. It specifies whether query results must be encrypted, for all queries that run in this workgroup."""

    kms_key: Optional[str] = Field(default=UNSET, alias="KmsKey")
    """For SSE_KMS and CSE_KMS, this is the KMS key ARN or ID."""


class EncryptionConfigurationDict(TypedDict):
    encryption_option: EncryptionOptionOrStr
    kms_key: NotRequired[str]
