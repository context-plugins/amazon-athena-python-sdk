from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePresignedNotebookUrlResponse(SdkBaseModel):
    notebook_url: str = Field(alias="NotebookUrl")
    """The URL of the notebook. The URL includes the authentication token and notebook file name and points directly to
    the opened notebook."""

    auth_token: str = Field(alias="AuthToken")
    """The authentication token for the notebook."""

    auth_token_expiration_time: int = Field(alias="AuthTokenExpirationTime")
    """The UTC epoch time when the authentication token expires."""


class CreatePresignedNotebookUrlResponseDict(TypedDict):
    notebook_url: str
    auth_token: str
    auth_token_expiration_time: int
