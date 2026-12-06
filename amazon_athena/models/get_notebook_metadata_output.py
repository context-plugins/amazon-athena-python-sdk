from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_metadata import NotebookMetadata, NotebookMetadataDict


class GetNotebookMetadataOutput(SdkBaseModel):
    notebook_metadata: Optional[NotebookMetadata] = Field(default=UNSET, alias="NotebookMetadata")


class GetNotebookMetadataOutputDict(TypedDict):
    notebook_metadata: NotRequired[NotebookMetadataDict]
