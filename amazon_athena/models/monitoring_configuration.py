from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_configuration import CloudWatchLoggingConfiguration, CloudWatchLoggingConfigurationDict
from .managed_logging_configuration import ManagedLoggingConfiguration, ManagedLoggingConfigurationDict
from .s3_logging_configuration import S3LoggingConfiguration, S3LoggingConfigurationDict


class MonitoringConfiguration(SdkBaseModel):
    cloud_watch_logging_configuration: Optional[CloudWatchLoggingConfiguration] = Field(
        default=UNSET, alias="CloudWatchLoggingConfiguration"
    )
    managed_logging_configuration: Optional[ManagedLoggingConfiguration] = Field(
        default=UNSET, alias="ManagedLoggingConfiguration"
    )
    s3_logging_configuration: Optional[S3LoggingConfiguration] = Field(default=UNSET, alias="S3LoggingConfiguration")


class MonitoringConfigurationDict(TypedDict):
    cloud_watch_logging_configuration: NotRequired[CloudWatchLoggingConfigurationDict]
    managed_logging_configuration: NotRequired[ManagedLoggingConfigurationDict]
    s3_logging_configuration: NotRequired[S3LoggingConfigurationDict]
