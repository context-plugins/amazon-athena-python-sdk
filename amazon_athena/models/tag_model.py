from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """A tag key. The tag key length is from 1 to 128 Unicode characters in UTF-8. You can use letters and numbers
    representable in UTF-8, and the following characters: + - = . _ : / @. Tag keys are case-sensitive and must be
    unique per resource."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A tag value. The tag value length is from 0 to 256 Unicode characters in UTF-8. You can use letters and numbers
    representable in UTF-8, and the following characters: + - = . _ : / @. Tag values are case-sensitive."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
