from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_amazon_athena_notebook_api import TypeAmazonAthenaNotebookApiOrStr


class NotebookMetadata(SdkBaseModel):
    notebook_id: Optional[str] = Field(default=UNSET, alias="NotebookId")
    """The notebook ID."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the notebook."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the Spark enabled workgroup to which the notebook belongs."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time when the notebook was created."""

    type_: Optional[TypeAmazonAthenaNotebookApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of notebook. Currently, the only valid type is IPYNB."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time when the notebook was last modified."""


class NotebookMetadataDict(TypedDict):
    notebook_id: NotRequired[str]
    name: NotRequired[str]
    work_group: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    type_: NotRequired[TypeAmazonAthenaNotebookApiOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
