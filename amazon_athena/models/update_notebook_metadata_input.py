from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateNotebookMetadataInput(SdkBaseModel):
    notebook_id: str = Field(alias="NotebookId")
    """The ID of the notebook to update the metadata for."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only
    once). This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services
    SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web
    Services CLI, you must provide this token or the action will fail."""

    name: str = Field(alias="Name")
    """The name to update the notebook to."""


class UpdateNotebookMetadataInputDict(TypedDict):
    notebook_id: str
    client_request_token: NotRequired[str]
    name: str
