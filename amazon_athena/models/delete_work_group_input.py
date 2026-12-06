from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteWorkGroupInput(SdkBaseModel):
    work_group: str = Field(alias="WorkGroup")
    """The unique name of the workgroup to delete."""

    recursive_delete_option: Optional[bool] = Field(default=UNSET, alias="RecursiveDeleteOption")
    """The option to delete the workgroup and its contents even if the workgroup contains any named queries, query
    executions, or notebooks."""


class DeleteWorkGroupInputDict(TypedDict):
    work_group: str
    recursive_delete_option: NotRequired[bool]
