from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterDefinition(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the notebook to search for."""


class FilterDefinitionDict(TypedDict):
    name: NotRequired[str]
