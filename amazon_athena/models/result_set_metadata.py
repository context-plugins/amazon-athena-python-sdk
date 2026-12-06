from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column_info import ColumnInfo, ColumnInfoDict


class ResultSetMetadata(SdkBaseModel):
    column_info: Optional[list[ColumnInfo]] = Field(default=UNSET, alias="ColumnInfo")
    """Information about the columns returned in a query result metadata."""


class ResultSetMetadataDict(TypedDict):
    column_info: NotRequired[list[ColumnInfoDict]]
