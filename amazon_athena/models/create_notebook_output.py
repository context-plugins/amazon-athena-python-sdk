from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateNotebookOutput(SdkBaseModel):
    notebook_id: Optional[str] = Field(default=UNSET, alias="NotebookId")
    """A unique identifier for the notebook."""


class CreateNotebookOutputDict(TypedDict):
    notebook_id: NotRequired[str]
