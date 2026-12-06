from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AthenaError(SdkBaseModel):
    error_category: Optional[int] = Field(default=UNSET, alias="ErrorCategory")
    """An integer value that specifies the category of a query failure error. The following list shows the category for
    each integer value. 1 - System 2 - User 3 - Other"""

    error_type: Optional[int] = Field(default=UNSET, alias="ErrorType")
    """An integer value that provides specific information about an Athena query error. For the meaning of specific
    values, see the Error Type Reference in the Amazon Athena User Guide."""

    retryable: Optional[bool] = Field(default=UNSET, alias="Retryable")
    """True if the query might succeed if resubmitted."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Contains a short description of the error that occurred."""


class AthenaErrorDict(TypedDict):
    error_category: NotRequired[int]
    error_type: NotRequired[int]
    retryable: NotRequired[bool]
    error_message: NotRequired[str]
