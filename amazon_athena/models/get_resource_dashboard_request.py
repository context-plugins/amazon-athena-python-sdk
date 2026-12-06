from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourceDashboardRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The The Amazon Resource Name (ARN) for a session."""


class GetResourceDashboardRequestDict(TypedDict):
    resource_arn: str
