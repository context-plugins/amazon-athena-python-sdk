from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Database(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the database."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description of the database."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """A set of custom key/value pairs."""


class DatabaseDict(TypedDict):
    name: str
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
