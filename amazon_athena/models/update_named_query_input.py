from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateNamedQueryInput(SdkBaseModel):
    named_query_id: str = Field(alias="NamedQueryId")
    """The unique identifier (UUID) of the query."""

    name: str = Field(alias="Name")
    """The name of the query."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The query description."""

    query_string: str = Field(alias="QueryString")
    """The contents of the query with all query statements."""


class UpdateNamedQueryInputDict(TypedDict):
    named_query_id: str
    name: str
    description: NotRequired[str]
    query_string: str
