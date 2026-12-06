from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .acl_configuration import AclConfiguration, AclConfigurationDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class ResultConfiguration(SdkBaseModel):
    output_location: Optional[str] = Field(default=UNSET, alias="OutputLocation")
    """The location in Amazon S3 where your query and calculation results are stored, such as
    s3://path/to/query/bucket/. To run the query, you must specify the query results location using one of the ways:
    either for individual queries using either this setting (client-side), or in the workgroup, using
    WorkGroupConfiguration. If none of them is set, Athena issues an error that no output location is provided. If
    workgroup settings override client-side settings, then the query uses the settings specified for the workgroup. See
    WorkGroupConfiguration$EnforceWorkGroupConfiguration."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that you expect to be the owner of the Amazon S3 bucket specified by
    ResultConfiguration$OutputLocation. If set, Athena uses the value for ExpectedBucketOwner when it makes Amazon S3
    calls to your specified output location. If the ExpectedBucketOwner Amazon Web Services account ID does not match
    the actual owner of the Amazon S3 bucket, the call fails with a permissions error. This is a client-side setting. If
    workgroup settings override client-side settings, then the query uses the ExpectedBucketOwner setting that is
    specified for the workgroup, and also use"""

    acl_configuration: Optional[AclConfiguration] = Field(default=UNSET, alias="AclConfiguration")


class ResultConfigurationDict(TypedDict):
    output_location: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    expected_bucket_owner: NotRequired[str]
    acl_configuration: NotRequired[AclConfigurationDict]
