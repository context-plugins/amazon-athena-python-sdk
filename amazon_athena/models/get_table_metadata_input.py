from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTableMetadataInput(SdkBaseModel):
    catalog_name: str = Field(alias="CatalogName")
    """The name of the data catalog that contains the database and table metadata to return."""

    database_name: str = Field(alias="DatabaseName")
    """The name of the database that contains the table metadata to return."""

    table_name: str = Field(alias="TableName")
    """The name of the table for which metadata is returned."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center
    enabled Glue Data Catalog."""


class GetTableMetadataInputDict(TypedDict):
    catalog_name: str
    database_name: str
    table_name: str
    work_group: NotRequired[str]
