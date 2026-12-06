from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """Specifies the ARN of the Athena resource to which tags are to be added."""

    tags: list[TagModel] = Field(alias="Tags")
    """A collection of one or more tags, separated by commas, to be added to an Athena resource."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
