from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetNamedQueryInput(SdkBaseModel):
    named_query_id: str = Field(alias="NamedQueryId")
    """The unique ID of the query. Use ListNamedQueries to get query IDs."""


class GetNamedQueryInputDict(TypedDict):
    named_query_id: str
