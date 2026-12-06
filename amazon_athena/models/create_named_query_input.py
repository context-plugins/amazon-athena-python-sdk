from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateNamedQueryInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The query name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The query description."""

    database: str = Field(alias="Database")
    """The database to which the query belongs."""

    query_string: str = Field(alias="QueryString")
    """The contents of the query with all query statements."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the query is idempotent (executes only once).
    If another CreateNamedQuery request is received, the same response is returned and another query is not created. If
    a parameter has changed, for example, the QueryString, an error is returned. This token is listed as not required
    because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for
    users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token
    or the action will fail."""

    work_group: Optional[str] = Field(default=UNSET, alias="WorkGroup")
    """The name of the workgroup in which the named query is being created."""


class CreateNamedQueryInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    database: str
    query_string: str
    client_request_token: NotRequired[str]
    work_group: NotRequired[str]
