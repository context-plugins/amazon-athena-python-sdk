from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_content_encryption_configuration import (
    CustomerContentEncryptionConfiguration,
    CustomerContentEncryptionConfigurationDict,
)
from .engine_configuration import EngineConfiguration, EngineConfigurationDict
from .engine_version import EngineVersion, EngineVersionDict
from .identity_center_configuration import IdentityCenterConfiguration, IdentityCenterConfigurationDict
from .managed_query_results_configuration import ManagedQueryResultsConfiguration, ManagedQueryResultsConfigurationDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .query_results_s3_access_grants_configuration import (
    QueryResultsS3AccessGrantsConfiguration,
    QueryResultsS3AccessGrantsConfigurationDict,
)
from .result_configuration import ResultConfiguration, ResultConfigurationDict
from .system_table_status import SystemTableStatus, SystemTableStatusDict


class WorkGroupConfiguration(SdkBaseModel):
    result_configuration: Optional[ResultConfiguration] = Field(default=UNSET, alias="ResultConfiguration")
    managed_query_results_configuration: Optional[ManagedQueryResultsConfiguration] = Field(
        default=UNSET, alias="ManagedQueryResultsConfiguration"
    )
    enforce_work_group_configuration: Optional[bool] = Field(default=UNSET, alias="EnforceWorkGroupConfiguration")
    """If set to "true", the settings for the workgroup override client-side settings. If set to "false", client-side
    settings are used. This property is not required for Apache Spark enabled workgroups. For more information, see
    Workgroup Settings Override Client-Side Settings."""

    publish_cloud_watch_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="PublishCloudWatchMetricsEnabled")
    """Indicates that the Amazon CloudWatch metrics are enabled for the workgroup."""

    bytes_scanned_cutoff_per_query: Optional[int] = Field(default=UNSET, alias="BytesScannedCutoffPerQuery")
    """The upper data usage limit (cutoff) for the amount of bytes a single query in a workgroup is allowed to scan."""

    requester_pays_enabled: Optional[bool] = Field(default=UNSET, alias="RequesterPaysEnabled")
    """If set to true, allows members assigned to a workgroup to reference Amazon S3 Requester Pays buckets in queries.
    If set to false, workgroup members cannot query data from Requester Pays buckets, and queries that retrieve data
    from Requester Pays buckets cause an error. The default is false. For more information about Requester Pays buckets,
    see Requester Pays Buckets in the Amazon Simple Storage Service Developer Guide."""

    engine_version: Optional[EngineVersion] = Field(default=UNSET, alias="EngineVersion")
    additional_configuration: Optional[str] = Field(default=UNSET, alias="AdditionalConfiguration")
    """Specifies a user defined JSON string that is passed to the notebook engine."""

    execution_role: Optional[str] = Field(default=UNSET, alias="ExecutionRole")
    """The ARN of the execution role used to access user resources for Spark sessions and IAM Identity Center enabled
    workgroups. This property applies only to Spark enabled workgroups and IAM Identity Center enabled workgroups. The
    property is required for IAM Identity Center enabled workgroups."""

    monitoring_configuration: Optional[MonitoringConfiguration] = Field(default=UNSET, alias="MonitoringConfiguration")
    engine_configuration: Optional[EngineConfiguration] = Field(default=UNSET, alias="EngineConfiguration")
    customer_content_encryption_configuration: Optional[CustomerContentEncryptionConfiguration] = Field(
        default=UNSET, alias="CustomerContentEncryptionConfiguration"
    )
    enable_minimum_encryption_configuration: Optional[bool] = Field(
        default=UNSET, alias="EnableMinimumEncryptionConfiguration"
    )
    """Enforces a minimal level of encryption for the workgroup for query and calculation results that are written to
    Amazon S3. When enabled, workgroup users can set encryption only to the minimum level set by the administrator or
    higher when they submit queries. The EnforceWorkGroupConfiguration setting takes precedence over the
    EnableMinimumEncryptionConfiguration flag. This means that if EnforceWorkGroupConfiguration is true, the
    EnableMinimumEncryptionConfiguration flag is ignored, and the workgroup configuration for encryption is used."""

    identity_center_configuration: Optional[IdentityCenterConfiguration] = Field(
        default=UNSET, alias="IdentityCenterConfiguration"
    )
    query_results_s3_access_grants_configuration: Optional[QueryResultsS3AccessGrantsConfiguration] = Field(
        default=UNSET, alias="QueryResultsS3AccessGrantsConfiguration"
    )
    system_table_statuses: Optional[list[SystemTableStatus]] = Field(default=UNSET, alias="SystemTableStatuses")
    """The read-only enablement status of each system table for the account. This field is returned by GetWorkGroup and
    is ignored on write."""


class WorkGroupConfigurationDict(TypedDict):
    result_configuration: NotRequired[ResultConfigurationDict]
    managed_query_results_configuration: NotRequired[ManagedQueryResultsConfigurationDict]
    enforce_work_group_configuration: NotRequired[bool]
    publish_cloud_watch_metrics_enabled: NotRequired[bool]
    bytes_scanned_cutoff_per_query: NotRequired[int]
    requester_pays_enabled: NotRequired[bool]
    engine_version: NotRequired[EngineVersionDict]
    additional_configuration: NotRequired[str]
    execution_role: NotRequired[str]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    engine_configuration: NotRequired[EngineConfigurationDict]
    customer_content_encryption_configuration: NotRequired[CustomerContentEncryptionConfigurationDict]
    enable_minimum_encryption_configuration: NotRequired[bool]
    identity_center_configuration: NotRequired[IdentityCenterConfigurationDict]
    query_results_s3_access_grants_configuration: NotRequired[QueryResultsS3AccessGrantsConfigurationDict]
    system_table_statuses: NotRequired[list[SystemTableStatusDict]]
