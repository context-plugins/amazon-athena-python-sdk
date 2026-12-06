from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .named_query import NamedQuery, NamedQueryDict


class GetNamedQueryOutput(SdkBaseModel):
    named_query: Optional[NamedQuery] = Field(default=UNSET, alias="NamedQuery")


class GetNamedQueryOutputDict(TypedDict):
    named_query: NotRequired[NamedQueryDict]
