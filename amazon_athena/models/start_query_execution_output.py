from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartQueryExecutionOutput(SdkBaseModel):
    query_execution_id: Optional[str] = Field(default=UNSET, alias="QueryExecutionId")
    """The unique ID of the query that ran as a result of this request."""


class StartQueryExecutionOutputDict(TypedDict):
    query_execution_id: NotRequired[str]
