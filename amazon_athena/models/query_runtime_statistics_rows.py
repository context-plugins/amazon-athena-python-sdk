from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryRuntimeStatisticsRows(SdkBaseModel):
    input_rows: Optional[int] = Field(default=UNSET, alias="InputRows")
    """The number of rows read to execute the query."""

    input_bytes: Optional[int] = Field(default=UNSET, alias="InputBytes")
    """The number of bytes read to execute the query."""

    output_bytes: Optional[int] = Field(default=UNSET, alias="OutputBytes")
    """The number of bytes returned by the query."""

    output_rows: Optional[int] = Field(default=UNSET, alias="OutputRows")
    """The number of rows returned by the query."""


class QueryRuntimeStatisticsRowsDict(TypedDict):
    input_rows: NotRequired[int]
    input_bytes: NotRequired[int]
    output_bytes: NotRequired[int]
    output_rows: NotRequired[int]
