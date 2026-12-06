from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .named_query import NamedQuery, NamedQueryDict
from .unprocessed_named_query_id import UnprocessedNamedQueryId, UnprocessedNamedQueryIdDict


class BatchGetNamedQueryOutput(SdkBaseModel):
    named_queries: Optional[list[NamedQuery]] = Field(default=UNSET, alias="NamedQueries")
    """Information about the named query IDs submitted."""

    unprocessed_named_query_ids: Optional[list[UnprocessedNamedQueryId]] = Field(
        default=UNSET, alias="UnprocessedNamedQueryIds"
    )
    """Information about provided query IDs."""


class BatchGetNamedQueryOutputDict(TypedDict):
    named_queries: NotRequired[list[NamedQueryDict]]
    unprocessed_named_query_ids: NotRequired[list[UnprocessedNamedQueryIdDict]]
