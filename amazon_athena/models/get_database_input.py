from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDatabaseInput(SdkBaseModel):
    catalog_name: str = Field(alias="CatalogName")
    """The name of the data catalog that contains the database to return."""

    database_name: str = Field(alias="DatabaseName")
    """The name of the database to return."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center
    enabled Glue Data Catalog."""


class GetDatabaseInputDict(TypedDict):
    catalog_name: str
    database_name: str
    work_group: NotRequired[str]
