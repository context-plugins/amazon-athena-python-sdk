from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AclConfiguration(SdkBaseModel):
    s3_acl_option: Literal["BUCKET_OWNER_FULL_CONTROL"] = Field(
        default="BUCKET_OWNER_FULL_CONTROL", alias="S3AclOption"
    )
    """The Amazon S3 canned ACL that Athena should specify when storing query results, including data files inserted by
    Athena as the result of statements like CTAS or INSERT INTO. Currently the only supported canned ACL is
    BUCKET_OWNER_FULL_CONTROL. If a query runs in a workgroup and the workgroup overrides client-side settings, then the
    Amazon S3 canned ACL specified in the workgroup's settings is used for all queries that run in the workgroup. For
    more information about Amazon S3 canned ACLs, see Canned ACL in the Amazon S3 User Guide."""


class AclConfigurationDict(TypedDict):
    s3_acl_option: Literal["BUCKET_OWNER_FULL_CONTROL"]
