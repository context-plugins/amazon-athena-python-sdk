from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database import Database, DatabaseDict


class GetDatabaseOutput(SdkBaseModel):
    database: Optional[Database] = Field(default=UNSET, alias="Database")


class GetDatabaseOutputDict(TypedDict):
    database: NotRequired[DatabaseDict]
