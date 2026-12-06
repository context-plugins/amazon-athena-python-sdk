from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryResultsS3AccessGrantsConfiguration(SdkBaseModel):
    enable_s3_access_grants: bool = Field(alias="EnableS3AccessGrants")
    """Specifies whether Amazon S3 access grants are enabled for query results."""

    create_user_level_prefix: Optional[bool] = Field(default=UNSET, alias="CreateUserLevelPrefix")
    """When enabled, appends the user ID as an Amazon S3 path prefix to the query result output location."""

    authentication_type: Literal["DIRECTORY_IDENTITY"] = Field(default="DIRECTORY_IDENTITY", alias="AuthenticationType")
    """The authentication type used for Amazon S3 access grants. Currently, only DIRECTORY_IDENTITY is supported."""


class QueryResultsS3AccessGrantsConfigurationDict(TypedDict):
    enable_s3_access_grants: bool
    create_user_level_prefix: NotRequired[bool]
    authentication_type: Literal["DIRECTORY_IDENTITY"]
