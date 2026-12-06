from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """Lists the tags for the resource with the specified ARN."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or null if there are no additional results for this request, where the
    request lists the tags for the resource with the specified ARN."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned per request that lists the tags for the resource."""


class ListTagsForResourceInputDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
