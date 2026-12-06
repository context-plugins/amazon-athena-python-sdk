from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_stage_plan_node import QueryStagePlanNode, QueryStagePlanNodeDict


class QueryStage(SdkBaseModel):
    stage_id: Optional[int] = Field(default=UNSET, alias="StageId")
    """The identifier for a stage."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """State of the stage after query execution."""

    output_bytes: Optional[int] = Field(default=UNSET, alias="OutputBytes")
    """The number of bytes output from the stage after execution."""

    output_rows: Optional[int] = Field(default=UNSET, alias="OutputRows")
    """The number of rows output from the stage after execution."""

    input_bytes: Optional[int] = Field(default=UNSET, alias="InputBytes")
    """The number of bytes input into the stage for execution."""

    input_rows: Optional[int] = Field(default=UNSET, alias="InputRows")
    """The number of rows input into the stage for execution."""

    execution_time: Optional[int] = Field(default=UNSET, alias="ExecutionTime")
    """Time taken to execute this stage."""

    query_stage_plan: Optional[QueryStagePlanNode] = Field(default=UNSET, alias="QueryStagePlan")
    sub_stages: Optional[list[QueryStage]] = Field(default=UNSET, alias="SubStages")
    """List of sub query stages that form this stage execution plan."""


class QueryStageDict(TypedDict):
    stage_id: NotRequired[int]
    state: NotRequired[str]
    output_bytes: NotRequired[int]
    output_rows: NotRequired[int]
    input_bytes: NotRequired[int]
    input_rows: NotRequired[int]
    execution_time: NotRequired[int]
    query_stage_plan: NotRequired[QueryStagePlanNodeDict]
    sub_stages: NotRequired[list[QueryStageDict]]
