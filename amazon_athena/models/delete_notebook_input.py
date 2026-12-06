from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNotebookInput(SdkBaseModel):
    notebook_id: str = Field(alias="NotebookId")
    """The ID of the notebook to delete."""


class DeleteNotebookInputDict(TypedDict):
    notebook_id: str
