from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListQueryExecutionsOutput(SdkBaseModel):
    query_execution_ids: Optional[list[str]] = Field(default=UNSET, alias="QueryExecutionIds")
    """The unique IDs of each query execution as an array of strings."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to be used by the next request if this request is truncated."""


class ListQueryExecutionsOutputDict(TypedDict):
    query_execution_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
