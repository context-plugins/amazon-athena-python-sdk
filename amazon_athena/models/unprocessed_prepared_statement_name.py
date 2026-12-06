from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedPreparedStatementName(SdkBaseModel):
    statement_name: Optional[str] = Field(default=UNSET, alias="StatementName")
    """The name of a prepared statement that could not be returned due to an error."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code returned when the request for the prepared statement failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message containing the reason why the prepared statement could not be returned. The following error
    messages are possible: INVALID_INPUT - The name of the prepared statement that was provided is not valid (for
    example, the name is too long). STATEMENT_NOT_FOUND - A prepared statement with the name provided could not be
    found. UNAUTHORIZED - The requester does not have permission to access the workgroup that contains the prepared
    statement."""


class UnprocessedPreparedStatementNameDict(TypedDict):
    statement_name: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
