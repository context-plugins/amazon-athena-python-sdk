from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .acl_configuration import AclConfiguration, AclConfigurationDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class ResultConfigurationUpdates(SdkBaseModel):
    output_location: Optional[str] = Field(default=UNSET, alias="OutputLocation")
    """The location in Amazon S3 where your query and calculation results are stored, such as
    s3://path/to/query/bucket/. If workgroup settings override client-side settings, then the query uses the location
    for the query results and the encryption configuration that are specified for the workgroup. The "workgroup settings
    override" is specified in EnforceWorkGroupConfiguration (true/false) in the WorkGroupConfiguration. See
    WorkGroupConfiguration$EnforceWorkGroupConfiguration."""

    remove_output_location: Optional[bool] = Field(default=UNSET, alias="RemoveOutputLocation")
    """If set to "true", indicates that the previously-specified query results location (also known as a client-side
    setting) for queries in this workgroup should be ignored and set to null. If set to "false" or not set, and a value
    is present in the OutputLocation in ResultConfigurationUpdates (the client-side setting), the OutputLocation in the
    workgroup's ResultConfiguration will be updated with the new value. For more information, see Workgroup Settings
    Override Client-Side Settings."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    remove_encryption_configuration: Optional[bool] = Field(default=UNSET, alias="RemoveEncryptionConfiguration")
    """If set to "true", indicates that the previously-specified encryption configuration (also known as the client-side
    setting) for queries in this workgroup should be ignored and set to null. If set to "false" or not set, and a value
    is present in the EncryptionConfiguration in ResultConfigurationUpdates (the client-side setting), the
    EncryptionConfiguration in the workgroup's ResultConfiguration will be updated with the new value. For more
    information, see Workgroup Settings Override Client-Side Settings."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that you expect to be the owner of the Amazon S3 bucket specified by
    ResultConfiguration$OutputLocation. If set, Athena uses the value for ExpectedBucketOwner when it makes Amazon S3
    calls to your specified output location. If the ExpectedBucketOwner Amazon Web Services account ID does not match
    the actual owner of the Amazon S3 bucket, the call fails with a permissions error. If workgroup settings override
    client-side settings, then the query uses the ExpectedBucketOwner setting that is specified for the workgroup, and
    also uses the location for storing quer"""

    remove_expected_bucket_owner: Optional[bool] = Field(default=UNSET, alias="RemoveExpectedBucketOwner")
    """If set to "true", removes the Amazon Web Services account ID previously specified for
    ResultConfiguration$ExpectedBucketOwner. If set to "false" or not set, and a value is present in the
    ExpectedBucketOwner in ResultConfigurationUpdates (the client-side setting), the ExpectedBucketOwner in the
    workgroup's ResultConfiguration is updated with the new value. For more information, see Workgroup Settings Override
    Client-Side Settings."""

    acl_configuration: Optional[AclConfiguration] = Field(default=UNSET, alias="AclConfiguration")
    remove_acl_configuration: Optional[bool] = Field(default=UNSET, alias="RemoveAclConfiguration")
    """If set to true, indicates that the previously-specified ACL configuration for queries in this workgroup should be
    ignored and set to null. If set to false or not set, and a value is present in the AclConfiguration of
    ResultConfigurationUpdates, the AclConfiguration in the workgroup's ResultConfiguration is updated with the new
    value. For more information, see Workgroup Settings Override Client-Side Settings."""


class ResultConfigurationUpdatesDict(TypedDict):
    output_location: NotRequired[str]
    remove_output_location: NotRequired[bool]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    remove_encryption_configuration: NotRequired[bool]
    expected_bucket_owner: NotRequired[str]
    remove_expected_bucket_owner: NotRequired[bool]
    acl_configuration: NotRequired[AclConfigurationDict]
    remove_acl_configuration: NotRequired[bool]
