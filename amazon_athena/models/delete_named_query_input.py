from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNamedQueryInput(SdkBaseModel):
    named_query_id: str = Field(alias="NamedQueryId")
    """The unique ID of the query to delete."""


class DeleteNamedQueryInputDict(TypedDict):
    named_query_id: str
