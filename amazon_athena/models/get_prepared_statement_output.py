from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prepared_statement import PreparedStatement, PreparedStatementDict


class GetPreparedStatementOutput(SdkBaseModel):
    prepared_statement: Optional[PreparedStatement] = Field(default=UNSET, alias="PreparedStatement")


class GetPreparedStatementOutputDict(TypedDict):
    prepared_statement: NotRequired[PreparedStatementDict]
