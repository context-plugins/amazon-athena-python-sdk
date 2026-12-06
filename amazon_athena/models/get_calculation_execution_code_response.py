from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCalculationExecutionCodeResponse(SdkBaseModel):
    code_block: Optional[str] = Field(default=UNSET, alias="CodeBlock")
    """The unencrypted code that was executed for the calculation."""


class GetCalculationExecutionCodeResponseDict(TypedDict):
    code_block: NotRequired[str]
