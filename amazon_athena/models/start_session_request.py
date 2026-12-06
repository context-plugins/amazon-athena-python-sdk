from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_configuration import EngineConfiguration, EngineConfigurationDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .tag_model import TagModel, TagModelDict


class StartSessionRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The session description."""

    work_group: str = Field(alias="WorkGroup")
    """The workgroup to which the session belongs."""

    engine_configuration: EngineConfiguration = Field(alias="EngineConfiguration")
    execution_role: Optional[str] = Field(default=UNSET, alias="ExecutionRole")
    """The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled
    workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups."""

    monitoring_configuration: Optional[MonitoringConfiguration] = Field(default=UNSET, alias="MonitoringConfiguration")
    notebook_version: Optional[str] = Field(default=UNSET, alias="NotebookVersion")
    """The notebook version. This value is supplied automatically for notebook sessions in the Athena console and is not
    required for programmatic session access. The only valid notebook version is Athena notebook version 1. If you
    specify a value for NotebookVersion, you must also specify a value for NotebookId. See
    EngineConfiguration$AdditionalConfigs."""

    session_idle_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="SessionIdleTimeoutInMinutes")
    """The idle timeout in minutes for the session."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the session is idempotent (executes only
    once). If another StartSessionRequest is received, the same response is returned and another session is not created.
    If a parameter has changed, an error is returned. This token is listed as not required because Amazon Web Services
    SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for users. If you are not using the
    Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of comma separated tags to add to the session that is created."""

    copy_work_group_tags: Optional[bool] = Field(default=UNSET, alias="CopyWorkGroupTags")
    """Copies the tags from the Workgroup to the Session when."""


class StartSessionRequestDict(TypedDict):
    description: NotRequired[str]
    work_group: str
    engine_configuration: EngineConfigurationDict
    execution_role: NotRequired[str]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    notebook_version: NotRequired[str]
    session_idle_timeout_in_minutes: NotRequired[int]
    client_request_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    copy_work_group_tags: NotRequired[bool]
