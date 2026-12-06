from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidRequestExceptionError(SdkBaseModel):
    athena_error_code: Optional[str] = Field(default=UNSET, alias="AthenaErrorCode")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class InvalidRequestExceptionErrorDict(TypedDict):
    athena_error_code: NotRequired[str]
    message: NotRequired[str]
