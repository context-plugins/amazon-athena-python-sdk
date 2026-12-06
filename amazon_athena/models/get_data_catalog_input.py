from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDataCatalogInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data catalog to return."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup. Required if making an IAM Identity Center request."""


class GetDataCatalogInputDict(TypedDict):
    name: str
    work_group: NotRequired[str]
