from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationDpuSizes(SdkBaseModel):
    application_runtime_id: Optional[str] = Field(default=UNSET, alias="ApplicationRuntimeId")
    """The name of the supported application runtime (for example, Athena notebook version 1)."""

    supported_dpu_sizes: Optional[list[int]] = Field(default=UNSET, alias="SupportedDPUSizes")
    """A list of the supported DPU sizes that the application runtime supports."""


class ApplicationDpuSizesDict(TypedDict):
    application_runtime_id: NotRequired[str]
    supported_dpu_sizes: NotRequired[list[int]]
