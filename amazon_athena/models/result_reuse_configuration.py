from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result_reuse_by_age_configuration import ResultReuseByAgeConfiguration, ResultReuseByAgeConfigurationDict


class ResultReuseConfiguration(SdkBaseModel):
    result_reuse_by_age_configuration: Optional[ResultReuseByAgeConfiguration] = Field(
        default=UNSET, alias="ResultReuseByAgeConfiguration"
    )


class ResultReuseConfigurationDict(TypedDict):
    result_reuse_by_age_configuration: NotRequired[ResultReuseByAgeConfigurationDict]
