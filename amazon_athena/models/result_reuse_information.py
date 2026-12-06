from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResultReuseInformation(SdkBaseModel):
    reused_previous_result: bool = Field(alias="ReusedPreviousResult")
    """True if a previous query result was reused; false if the result was generated from a new run of the query."""


class ResultReuseInformationDict(TypedDict):
    reused_previous_result: bool
