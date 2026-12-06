from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportNotebookOutput(SdkBaseModel):
    notebook_id: Optional[str] = Field(default=UNSET, alias="NotebookId")
    """The ID assigned to the imported notebook."""


class ImportNotebookOutputDict(TypedDict):
    notebook_id: NotRequired[str]
