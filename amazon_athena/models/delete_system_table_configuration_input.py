from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSystemTableConfigurationInput(SdkBaseModel):
    table_name: Literal["ALL"] = Field(default="ALL", alias="TableName")
    """The system table configuration to delete. The only accepted value is ALL."""


class DeleteSystemTableConfigurationInputDict(TypedDict):
    table_name: Literal["ALL"]
