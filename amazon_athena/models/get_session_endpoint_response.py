from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class GetSessionEndpointResponse(SdkBaseModel):
    endpoint_url: str = Field(alias="EndpointUrl")
    """The endpoint for connecting to the session."""

    auth_token: str = Field(alias="AuthToken")
    """Authentication token for the connection"""

    auth_token_expiration_time: RFC3339DateTime = Field(alias="AuthTokenExpirationTime")
    """Expiration time of the auth token."""


class GetSessionEndpointResponseDict(TypedDict):
    endpoint_url: str
    auth_token: str
    auth_token_expiration_time: RFC3339DateTime
