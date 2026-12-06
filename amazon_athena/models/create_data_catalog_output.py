from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_catalog import DataCatalog, DataCatalogDict


class CreateDataCatalogOutput(SdkBaseModel):
    data_catalog: Optional[DataCatalog] = Field(default=UNSET, alias="DataCatalog")


class CreateDataCatalogOutputDict(TypedDict):
    data_catalog: NotRequired[DataCatalogDict]
