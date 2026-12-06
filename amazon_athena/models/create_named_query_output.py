from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateNamedQueryOutput(SdkBaseModel):
    named_query_id: Optional[str] = Field(default=UNSET, alias="NamedQueryId")
    """The unique ID of the query."""


class CreateNamedQueryOutputDict(TypedDict):
    named_query_id: NotRequired[str]
