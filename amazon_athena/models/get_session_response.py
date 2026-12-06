from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_configuration import EngineConfiguration, EngineConfigurationDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .session_configuration import SessionConfiguration, SessionConfigurationDict
from .session_statistics import SessionStatistics, SessionStatisticsDict
from .session_status import SessionStatus, SessionStatusDict


class GetSessionResponse(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The session ID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The session description."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The workgroup to which the session belongs."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version used by the session (for example, PySpark engine version 3). You can get a list of engine
    versions by calling ListEngineVersions."""

    engine_configuration: Optional[EngineConfiguration] = Field(default=UNSET, alias="EngineConfiguration")
    notebook_version: Optional[str] = Field(default=UNSET, alias="NotebookVersion")
    """The notebook version."""

    monitoring_configuration: Optional[MonitoringConfiguration] = Field(default=UNSET, alias="MonitoringConfiguration")
    session_configuration: Optional[SessionConfiguration] = Field(default=UNSET, alias="SessionConfiguration")
    status: Optional[SessionStatus] = Field(default=UNSET, alias="Status")
    statistics: Optional[SessionStatistics] = Field(default=UNSET, alias="Statistics")


class GetSessionResponseDict(TypedDict):
    session_id: NotRequired[str]
    description: NotRequired[str]
    work_group: NotRequired[str]
    engine_version: NotRequired[str]
    engine_configuration: NotRequired[EngineConfigurationDict]
    notebook_version: NotRequired[str]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    session_configuration: NotRequired[SessionConfigurationDict]
    status: NotRequired[SessionStatusDict]
    statistics: NotRequired[SessionStatisticsDict]
