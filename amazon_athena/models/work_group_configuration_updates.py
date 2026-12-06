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
from .managed_query_results_configuration_updates import (
    ManagedQueryResultsConfigurationUpdates,
    ManagedQueryResultsConfigurationUpdatesDict,
)
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .query_results_s3_access_grants_configuration import (
    QueryResultsS3AccessGrantsConfiguration,
    QueryResultsS3AccessGrantsConfigurationDict,
)
from .result_configuration_updates import ResultConfigurationUpdates, ResultConfigurationUpdatesDict


class WorkGroupConfigurationUpdates(SdkBaseModel):
    enforce_work_group_configuration: Optional[bool] = Field(default=UNSET, alias="EnforceWorkGroupConfiguration")
    """If set to "true", the settings for the workgroup override client-side settings. If set to "false" client-side
    settings are used. For more information, see Workgroup Settings Override Client-Side Settings."""

    result_configuration_updates: Optional[ResultConfigurationUpdates] = Field(
        default=UNSET, alias="ResultConfigurationUpdates"
    )
    managed_query_results_configuration_updates: Optional[ManagedQueryResultsConfigurationUpdates] = Field(
        default=UNSET, alias="ManagedQueryResultsConfigurationUpdates"
    )
    publish_cloud_watch_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="PublishCloudWatchMetricsEnabled")
    """Indicates whether this workgroup enables publishing metrics to Amazon CloudWatch."""

    bytes_scanned_cutoff_per_query: Optional[int] = Field(default=UNSET, alias="BytesScannedCutoffPerQuery")
    """The upper limit (cutoff) for the amount of bytes a single query in a workgroup is allowed to scan."""

    remove_bytes_scanned_cutoff_per_query: Optional[bool] = Field(
        default=UNSET, alias="RemoveBytesScannedCutoffPerQuery"
    )
    """Indicates that the data usage control limit per query is removed.
    WorkGroupConfiguration$BytesScannedCutoffPerQuery"""

    requester_pays_enabled: Optional[bool] = Field(default=UNSET, alias="RequesterPaysEnabled")
    """If set to true, allows members assigned to a workgroup to specify Amazon S3 Requester Pays buckets in queries. If
    set to false, workgroup members cannot query data from Requester Pays buckets, and queries that retrieve data from
    Requester Pays buckets cause an error. The default is false. For more information about Requester Pays buckets, see
    Requester Pays Buckets in the Amazon Simple Storage Service Developer Guide."""

    engine_version: Optional[EngineVersion] = Field(default=UNSET, alias="EngineVersion")
    remove_customer_content_encryption_configuration: Optional[bool] = Field(
        default=UNSET, alias="RemoveCustomerContentEncryptionConfiguration"
    )
    """Removes content encryption configuration from an Apache Spark-enabled Athena workgroup."""

    additional_configuration: Optional[str] = Field(default=UNSET, alias="AdditionalConfiguration")
    """Contains a user defined string in JSON format for a Spark-enabled workgroup."""

    execution_role: Optional[str] = Field(default=UNSET, alias="ExecutionRole")
    """The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled
    workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups."""

    customer_content_encryption_configuration: Optional[CustomerContentEncryptionConfiguration] = Field(
        default=UNSET, alias="CustomerContentEncryptionConfiguration"
    )
    enable_minimum_encryption_configuration: Optional[bool] = Field(
        default=UNSET, alias="EnableMinimumEncryptionConfiguration"
    )
    """Enforces a minimal level of encryption for the workgroup for query and calculation results that are written to
    Amazon S3. When enabled, workgroup users can set encryption only to the minimum level set by the administrator or
    higher when they submit queries. This setting does not apply to Spark-enabled workgroups. The
    EnforceWorkGroupConfiguration setting takes precedence over the EnableMinimumEncryptionConfiguration flag. This
    means that if EnforceWorkGroupConfiguration is true, the EnableMinimumEncryptionConfiguration flag is ignored, and
    the workgroup configuration for encryption is used."""

    query_results_s3_access_grants_configuration: Optional[QueryResultsS3AccessGrantsConfiguration] = Field(
        default=UNSET, alias="QueryResultsS3AccessGrantsConfiguration"
    )
    monitoring_configuration: Optional[MonitoringConfiguration] = Field(default=UNSET, alias="MonitoringConfiguration")
    engine_configuration: Optional[EngineConfiguration] = Field(default=UNSET, alias="EngineConfiguration")


class WorkGroupConfigurationUpdatesDict(TypedDict):
    enforce_work_group_configuration: NotRequired[bool]
    result_configuration_updates: NotRequired[ResultConfigurationUpdatesDict]
    managed_query_results_configuration_updates: NotRequired[ManagedQueryResultsConfigurationUpdatesDict]
    publish_cloud_watch_metrics_enabled: NotRequired[bool]
    bytes_scanned_cutoff_per_query: NotRequired[int]
    remove_bytes_scanned_cutoff_per_query: NotRequired[bool]
    requester_pays_enabled: NotRequired[bool]
    engine_version: NotRequired[EngineVersionDict]
    remove_customer_content_encryption_configuration: NotRequired[bool]
    additional_configuration: NotRequired[str]
    execution_role: NotRequired[str]
    customer_content_encryption_configuration: NotRequired[CustomerContentEncryptionConfigurationDict]
    enable_minimum_encryption_configuration: NotRequired[bool]
    query_results_s3_access_grants_configuration: NotRequired[QueryResultsS3AccessGrantsConfigurationDict]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    engine_configuration: NotRequired[EngineConfigurationDict]
