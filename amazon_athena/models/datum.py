from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Datum(SdkBaseModel):
    var_char_value: Optional[str] = Field(default=UNSET, alias="VarCharValue")
    """The value of the datum."""


class DatumDict(TypedDict):
    var_char_value: NotRequired[str]
