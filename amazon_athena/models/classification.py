from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Classification(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the configuration classification."""

    properties: Optional[dict[str, str]] = Field(default=UNSET, alias="Properties")
    """A set of properties specified within a configuration classification."""


class ClassificationDict(TypedDict):
    name: NotRequired[str]
    properties: NotRequired[dict[str, str]]
