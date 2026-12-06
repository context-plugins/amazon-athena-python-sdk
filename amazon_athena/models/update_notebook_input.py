from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateNotebookInput(SdkBaseModel):
    notebook_id: str = Field(alias="NotebookId")
    """The ID of the notebook to update."""

    payload: str = Field(alias="Payload")
    """The updated content for the notebook."""

    type_: Literal["IPYNB"] = Field(default="IPYNB", alias="Type")
    """The notebook content type. Currently, the only valid type is IPYNB."""

    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The active notebook session ID. Required if the notebook has an active session."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only
    once). This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services
    SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web
    Services CLI, you must provide this token or the action will fail."""


class UpdateNotebookInputDict(TypedDict):
    notebook_id: str
    payload: str
    type_: Literal["IPYNB"]
    session_id: NotRequired[str]
    client_request_token: NotRequired[str]
