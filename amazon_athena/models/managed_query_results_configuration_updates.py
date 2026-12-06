from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_query_results_encryption_configuration import (
    ManagedQueryResultsEncryptionConfiguration,
    ManagedQueryResultsEncryptionConfigurationDict,
)


class ManagedQueryResultsConfigurationUpdates(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """If set to true, specifies that Athena manages query results in Athena owned storage."""

    encryption_configuration: Optional[ManagedQueryResultsEncryptionConfiguration] = Field(
        default=UNSET, alias="EncryptionConfiguration"
    )
    remove_encryption_configuration: Optional[bool] = Field(default=UNSET, alias="RemoveEncryptionConfiguration")
    """If set to true, it removes workgroup from Athena owned storage. The existing query results are cleaned up after
    24hrs. You must provide query results in location specified under ResultConfiguration$OutputLocation."""


class ManagedQueryResultsConfigurationUpdatesDict(TypedDict):
    enabled: NotRequired[bool]
    encryption_configuration: NotRequired[ManagedQueryResultsEncryptionConfigurationDict]
    remove_encryption_configuration: NotRequired[bool]
