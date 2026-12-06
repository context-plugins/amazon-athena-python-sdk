from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_metadata import TableMetadata, TableMetadataDict


class GetTableMetadataOutput(SdkBaseModel):
    table_metadata: Optional[TableMetadata] = Field(default=UNSET, alias="TableMetadata")


class GetTableMetadataOutputDict(TypedDict):
    table_metadata: NotRequired[TableMetadataDict]
