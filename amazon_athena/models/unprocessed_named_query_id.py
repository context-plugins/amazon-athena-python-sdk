from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedNamedQueryId(SdkBaseModel):
    named_query_id: Optional[str] = Field(default=UNSET, alias="NamedQueryId")
    """The unique identifier of the named query."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code returned when the processing request for the named query failed, if applicable."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message returned when the processing request for the named query failed, if applicable."""


class UnprocessedNamedQueryIdDict(TypedDict):
    named_query_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
