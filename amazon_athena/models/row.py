from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datum import Datum, DatumDict


class Row(SdkBaseModel):
    data: Optional[list[Datum]] = Field(default=UNSET, alias="Data")
    """The data that populates a row in a query result table."""


class RowDict(TypedDict):
    data: NotRequired[list[DatumDict]]
