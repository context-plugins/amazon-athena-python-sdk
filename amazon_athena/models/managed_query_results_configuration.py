from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_query_results_encryption_configuration import (
    ManagedQueryResultsEncryptionConfiguration,
    ManagedQueryResultsEncryptionConfigurationDict,
)


class ManagedQueryResultsConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """If set to true, allows you to store query results in Athena owned storage. If set to false, workgroup member
    stores query results in location specified under ResultConfiguration$OutputLocation. The default is false. A
    workgroup cannot have the ResultConfiguration$OutputLocation parameter when you set this field to true."""

    encryption_configuration: Optional[ManagedQueryResultsEncryptionConfiguration] = Field(
        default=UNSET, alias="EncryptionConfiguration"
    )


class ManagedQueryResultsConfigurationDict(TypedDict):
    enabled: bool
    encryption_configuration: NotRequired[ManagedQueryResultsEncryptionConfigurationDict]
