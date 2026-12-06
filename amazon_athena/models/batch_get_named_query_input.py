from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetNamedQueryInput(SdkBaseModel):
    named_query_ids: list[str] = Field(alias="NamedQueryIds")
    """An array of query IDs."""


class BatchGetNamedQueryInputDict(TypedDict):
    named_query_ids: list[str]
