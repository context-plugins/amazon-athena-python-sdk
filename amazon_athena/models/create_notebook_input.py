from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateNotebookInput(SdkBaseModel):
    work_group: str = Field(alias="WorkGroup")
    """The name of the Spark enabled workgroup in which the notebook will be created."""

    name: str = Field(alias="Name")
    """The name of the ipynb file to be created in the Spark workgroup, without the .ipynb extension."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only
    once). This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services
    SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web
    Services CLI, you must provide this token or the action will fail."""


class CreateNotebookInputDict(TypedDict):
    work_group: str
    name: str
    client_request_token: NotRequired[str]
