from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionStatistics(SdkBaseModel):
    dpu_execution_in_millis: Optional[int] = Field(default=UNSET, alias="DpuExecutionInMillis")
    """The data processing unit execution time for a session in milliseconds."""


class SessionStatisticsDict(TypedDict):
    dpu_execution_in_millis: NotRequired[int]
