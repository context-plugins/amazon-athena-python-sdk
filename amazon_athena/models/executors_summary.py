from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.executor_state import ExecutorStateOrStr
from .enums.executor_type import ExecutorTypeOrStr


class ExecutorsSummary(SdkBaseModel):
    executor_id: str = Field(alias="ExecutorId")
    """The UUID of the executor."""

    executor_type: Optional[ExecutorTypeOrStr] = Field(default=UNSET, alias="ExecutorType")
    """The type of executor used for the application (COORDINATOR, GATEWAY, or WORKER)."""

    start_date_time: Optional[int] = Field(default=UNSET, alias="StartDateTime")
    """The date and time that the executor started."""

    termination_date_time: Optional[int] = Field(default=UNSET, alias="TerminationDateTime")
    """The date and time that the executor was terminated."""

    executor_state: Optional[ExecutorStateOrStr] = Field(default=UNSET, alias="ExecutorState")
    """The processing state of the executor. A description of each state follows. CREATING - The executor is being
    started, including acquiring resources. CREATED - The executor has been started. REGISTERED - The executor has been
    registered. TERMINATING - The executor is in the process of shutting down. TERMINATED - The executor is no longer
    running. FAILED - Due to a failure, the executor is no longer running."""

    executor_size: Optional[int] = Field(default=UNSET, alias="ExecutorSize")
    """The smallest unit of compute that a session can request from Athena. Size is measured in data processing unit
    (DPU) values, a relative measure of processing power."""


class ExecutorsSummaryDict(TypedDict):
    executor_id: str
    executor_type: NotRequired[ExecutorTypeOrStr]
    start_date_time: NotRequired[int]
    termination_date_time: NotRequired[int]
    executor_state: NotRequired[ExecutorStateOrStr]
    executor_size: NotRequired[int]
