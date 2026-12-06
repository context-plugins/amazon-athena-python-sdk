from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryStagePlanNode(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the query stage plan that describes the operation this stage is performing as part of query execution."""

    identifier: Optional[str] = Field(default=UNSET, alias="Identifier")
    """Information about the operation this query stage plan node is performing."""

    children: Optional[list[QueryStagePlanNode]] = Field(default=UNSET, alias="Children")
    """Stage plan information such as name, identifier, sub plans, and remote sources of child plan nodes/"""

    remote_sources: Optional[list[str]] = Field(default=UNSET, alias="RemoteSources")
    """Source plan node IDs."""


class QueryStagePlanNodeDict(TypedDict):
    name: NotRequired[str]
    identifier: NotRequired[str]
    children: NotRequired[list[QueryStagePlanNodeDict]]
    remote_sources: NotRequired[list[str]]
