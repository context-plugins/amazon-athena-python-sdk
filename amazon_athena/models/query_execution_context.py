from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryExecutionContext(SdkBaseModel):
    database: Optional[str] = Field(default=UNSET, alias="Database")
    """The name of the database used in the query execution. The database must exist in the catalog."""

    catalog: Optional[str] = Field(default=UNSET, alias="Catalog")
    """The name of the data catalog used in the query execution."""


class QueryExecutionContextDict(TypedDict):
    database: NotRequired[str]
    catalog: NotRequired[str]
