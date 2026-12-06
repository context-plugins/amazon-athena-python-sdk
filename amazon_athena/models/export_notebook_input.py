from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportNotebookInput(SdkBaseModel):
    notebook_id: str = Field(alias="NotebookId")
    """The ID of the notebook to export."""


class ExportNotebookInputDict(TypedDict):
    notebook_id: str
