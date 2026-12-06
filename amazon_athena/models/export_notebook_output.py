from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_metadata import NotebookMetadata, NotebookMetadataDict


class ExportNotebookOutput(SdkBaseModel):
    notebook_metadata: Optional[NotebookMetadata] = Field(default=UNSET, alias="NotebookMetadata")
    payload: Optional[str] = Field(default=UNSET, alias="Payload")
    """The content of the exported notebook."""


class ExportNotebookOutputDict(TypedDict):
    notebook_metadata: NotRequired[NotebookMetadataDict]
    payload: NotRequired[str]
