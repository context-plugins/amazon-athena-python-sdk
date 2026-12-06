from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .column import Column, ColumnDict


class TableMetadata(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the table."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time that the table was created."""

    last_access_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAccessTime")
    """The last time the table was accessed."""

    table_type: Optional[str] = Field(default=UNSET, alias="TableType")
    """The type of table. In Athena, only EXTERNAL_TABLE is supported."""

    columns: Optional[list[Column]] = Field(default=UNSET, alias="Columns")
    """A list of the columns in the table."""

    partition_keys: Optional[list[Column]] = Field(default=UNSET, alias="PartitionKeys")
    """A list of the partition keys in the table."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """A set of custom key/value pairs for table properties."""


class TableMetadataDict(TypedDict):
    name: str
    create_time: NotRequired[RFC3339DateTime]
    last_access_time: NotRequired[RFC3339DateTime]
    table_type: NotRequired[str]
    columns: NotRequired[list[ColumnDict]]
    partition_keys: NotRequired[list[ColumnDict]]
    parameters: NotRequired[dict[str, str]]
