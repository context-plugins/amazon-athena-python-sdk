from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SystemTableStatus(SdkBaseModel):
    table_name: Literal["QUERY_EXECUTIONS"] = Field(default="QUERY_EXECUTIONS", alias="TableName")
    """The name of the system table, such as QUERY_EXECUTIONS."""

    enabled: bool = Field(alias="Enabled")
    """Indicates whether the system table is enabled for the account."""


class SystemTableStatusDict(TypedDict):
    table_name: Literal["QUERY_EXECUTIONS"]
    enabled: bool
