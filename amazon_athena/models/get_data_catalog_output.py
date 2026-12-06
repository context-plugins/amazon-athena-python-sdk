from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_catalog import DataCatalog, DataCatalogDict


class GetDataCatalogOutput(SdkBaseModel):
    data_catalog: Optional[DataCatalog] = Field(default=UNSET, alias="DataCatalog")


class GetDataCatalogOutputDict(TypedDict):
    data_catalog: NotRequired[DataCatalogDict]
