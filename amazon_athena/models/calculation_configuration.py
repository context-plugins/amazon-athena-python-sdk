from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalculationConfiguration(SdkBaseModel):
    code_block: Optional[str] = Field(default=UNSET, alias="CodeBlock")
    """A string that contains the code for the calculation."""


class CalculationConfigurationDict(TypedDict):
    code_block: NotRequired[str]
