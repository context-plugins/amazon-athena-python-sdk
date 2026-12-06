from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportNotebookInput(SdkBaseModel):
    work_group: str = Field(alias="WorkGroup")
    """The name of the Spark enabled workgroup to import the notebook to."""

    name: str = Field(alias="Name")
    """The name of the notebook to import."""

    payload: Optional[str] = Field(default=UNSET, alias="Payload")
    """The notebook content to be imported. The payload must be in ipynb format."""

    type_: Literal["IPYNB"] = Field(default="IPYNB", alias="Type")
    """The notebook content type. Currently, the only valid type is IPYNB."""

    notebook_s3_location_uri: Optional[str] = Field(default=UNSET, alias="NotebookS3LocationUri")
    """A URI that specifies the Amazon S3 location of a notebook file in ipynb format."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to import the notebook is idempotent (executes only
    once). This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services
    SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web
    Services CLI, you must provide this token or the action will fail."""


class ImportNotebookInputDict(TypedDict):
    work_group: str
    name: str
    payload: NotRequired[str]
    type_: Literal["IPYNB"]
    notebook_s3_location_uri: NotRequired[str]
    client_request_token: NotRequired[str]
