from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionOption(str, Enum):
    """Indicates whether Amazon S3 server-side encryption with Amazon S3-managed keys (SSE_S3), server-side encryption
    with KMS-managed keys (SSE_KMS), or client-side encryption with KMS-managed keys (CSE_KMS) is used. If a query runs
    in a workgroup and the workgroup overrides client-side settings, then the workgroup's setting for encryption is
    used. It specifies whether query results must be encrypted, for all queries that run in this workgroup."""

    SSE_S3 = "SSE_S3"
    SSE_KMS = "SSE_KMS"
    CSE_KMS = "CSE_KMS"

    __str__ = str.__str__


EncryptionOptionOrStr: TypeAlias = Annotated[EncryptionOption | str, open_enum_validator(EncryptionOption)]
