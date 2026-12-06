from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourceDashboardResponse(SdkBaseModel):
    url: str = Field(alias="Url")
    """The Live UI/Persistence UI url for a session."""


class GetResourceDashboardResponseDict(TypedDict):
    url: str
