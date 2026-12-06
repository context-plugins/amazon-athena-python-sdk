from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """Specifies the ARN of the resource from which tags are to be removed."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A comma-separated list of one or more tag keys whose tags are to be removed from the specified resource."""


class UntagResourceInputDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
