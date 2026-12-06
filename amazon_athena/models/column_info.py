from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nullable import NullableOrStr


class ColumnInfo(SdkBaseModel):
    catalog_name: Optional[str] = Field(default=UNSET, alias="CatalogName")
    """The catalog to which the query results belong."""

    schema_name: Optional[str] = Field(default=UNSET, alias="SchemaName")
    """The schema name (database name) to which the query results belong."""

    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The table name for the query results."""

    name: str = Field(alias="Name")
    """The name of the column."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A column label."""

    type_: str = Field(alias="Type")
    """The data type of the column."""

    precision: Optional[int] = Field(default=UNSET, alias="Precision")
    """For DECIMAL data types, specifies the total number of digits, up to 38. For performance reasons, we recommend up
    to 18 digits."""

    scale: Optional[int] = Field(default=UNSET, alias="Scale")
    """For DECIMAL data types, specifies the total number of digits in the fractional part of the value. Defaults to
    0."""

    nullable: Optional[NullableOrStr] = Field(default=UNSET, alias="Nullable")
    """Unsupported constraint. This value always shows as UNKNOWN."""

    case_sensitive: Optional[bool] = Field(default=UNSET, alias="CaseSensitive")
    """Indicates whether values in the column are case-sensitive."""


class ColumnInfoDict(TypedDict):
    catalog_name: NotRequired[str]
    schema_name: NotRequired[str]
    table_name: NotRequired[str]
    name: str
    label: NotRequired[str]
    type_: str
    precision: NotRequired[int]
    scale: NotRequired[int]
    nullable: NotRequired[NullableOrStr]
    case_sensitive: NotRequired[bool]
