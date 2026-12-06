from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class SessionConfiguration(SdkBaseModel):
    execution_role: Optional[str] = Field(default=UNSET, alias="ExecutionRole")
    """The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled
    workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups."""

    working_directory: Optional[str] = Field(default=UNSET, alias="WorkingDirectory")
    """The Amazon S3 location that stores information for the notebook."""

    idle_timeout_seconds: Optional[int] = Field(default=UNSET, alias="IdleTimeoutSeconds")
    """The idle timeout in seconds for the session."""

    session_idle_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="SessionIdleTimeoutInMinutes")
    """The idle timeout in seconds for the session."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")


class SessionConfigurationDict(TypedDict):
    execution_role: NotRequired[str]
    working_directory: NotRequired[str]
    idle_timeout_seconds: NotRequired[int]
    session_idle_timeout_in_minutes: NotRequired[int]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
