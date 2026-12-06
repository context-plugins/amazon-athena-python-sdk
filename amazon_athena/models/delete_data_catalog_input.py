from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDataCatalogInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data catalog to delete."""

    delete_catalog_only: Optional[bool] = Field(default=UNSET, alias="DeleteCatalogOnly")
    """Deletes the Athena Data Catalog. You can only use this with the FEDERATED catalogs. You usually perform this
    before registering the connector with Glue Data Catalog. After deletion, you will have to manage the Glue Connection
    and Lambda function."""


class DeleteDataCatalogInputDict(TypedDict):
    name: str
    delete_catalog_only: NotRequired[bool]
