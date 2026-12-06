from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result_set_metadata import ResultSetMetadata, ResultSetMetadataDict
from .row import Row, RowDict


class ResultSet(SdkBaseModel):
    rows: Optional[list[Row]] = Field(default=UNSET, alias="Rows")
    """The rows in the table."""

    result_set_metadata: Optional[ResultSetMetadata] = Field(default=UNSET, alias="ResultSetMetadata")


class ResultSetDict(TypedDict):
    rows: NotRequired[list[RowDict]]
    result_set_metadata: NotRequired[ResultSetMetadataDict]
