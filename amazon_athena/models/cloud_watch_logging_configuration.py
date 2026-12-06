from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLoggingConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Enables CloudWatch logging."""

    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The name of the log group in Amazon CloudWatch Logs where you want to publish your logs."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="LogStreamNamePrefix")
    """Prefix for the CloudWatch log stream name."""

    log_types: Optional[dict[str, Any]] = Field(default=UNSET, alias="LogTypes")
    """The types of logs that you want to publish to CloudWatch."""


class CloudWatchLoggingConfigurationDict(TypedDict):
    enabled: bool
    log_group: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
    log_types: NotRequired[dict[str, Any]]
