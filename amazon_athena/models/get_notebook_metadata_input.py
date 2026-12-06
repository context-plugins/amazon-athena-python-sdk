from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetNotebookMetadataInput(SdkBaseModel):
    notebook_id: str = Field(alias="NotebookId")
    """The ID of the notebook whose metadata is to be retrieved."""


class GetNotebookMetadataInputDict(TypedDict):
    notebook_id: str
