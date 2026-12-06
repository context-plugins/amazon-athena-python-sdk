from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResultReuseByAgeConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """True if previous query results can be reused when the query is run; otherwise, false. The default is false."""

    max_age_in_minutes: Optional[int] = Field(default=UNSET, alias="MaxAgeInMinutes")
    """Specifies, in minutes, the maximum age of a previous query result that Athena should consider for reuse. The
    default is 60."""


class ResultReuseByAgeConfigurationDict(TypedDict):
    enabled: bool
    max_age_in_minutes: NotRequired[int]
