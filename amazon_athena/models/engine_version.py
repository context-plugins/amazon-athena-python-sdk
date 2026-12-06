from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EngineVersion(SdkBaseModel):
    selected_engine_version: Optional[str] = Field(default=UNSET, alias="SelectedEngineVersion")
    """The engine version requested by the user. Possible values are determined by the output of ListEngineVersions,
    including AUTO. The default is AUTO."""

    effective_engine_version: Optional[str] = Field(default=UNSET, alias="EffectiveEngineVersion")
    """Read only. The engine version on which the query runs. If the user requests a valid engine version other than
    Auto, the effective engine version is the same as the engine version that the user requested. If the user requests
    Auto, the effective engine version is chosen by Athena. When a request to update the engine version is made by a
    CreateWorkGroup or UpdateWorkGroup operation, the EffectiveEngineVersion field is ignored."""


class EngineVersionDict(TypedDict):
    selected_engine_version: NotRequired[str]
    effective_engine_version: NotRequired[str]
