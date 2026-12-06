from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Column(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the column."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The data type of the column."""

    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """Optional information about the column."""


class ColumnDict(TypedDict):
    name: str
    type_: NotRequired[str]
    comment: NotRequired[str]
