from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NamedQuery(SdkBaseModel):
    name: str = Field(alias="Name")
    """The query name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The query description."""

    database: str = Field(alias="Database")
    """The database to which the query belongs."""

    query_string: str = Field(alias="QueryString")
    """The SQL statements that make up the query."""

    named_query_id: Optional[str] = Field(default=UNSET, alias="NamedQueryId")
    """The unique identifier of the query."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup that contains the named query."""


class NamedQueryDict(TypedDict):
    name: str
    description: NotRequired[str]
    database: str
    query_string: str
    named_query_id: NotRequired[str]
    work_group: NotRequired[str]
