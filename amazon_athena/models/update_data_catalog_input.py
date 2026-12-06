from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_update_data_catalog_input import TypeUpdateDataCatalogInputOrStr


class UpdateDataCatalogInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data catalog to update. The catalog name must be unique for the Amazon Web Services account and
    can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length
    constraint of 256 is reserved for use by Athena."""

    type_: TypeUpdateDataCatalogInputOrStr = Field(alias="Type")
    """Specifies the type of data catalog to update. Specify LAMBDA for a federated catalog, HIVE for an external hive
    metastore, or GLUE for an Glue Data Catalog."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """New or modified text that describes the data catalog."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """Specifies the Lambda function or functions to use for updating the data catalog. This is a mapping whose values
    depend on the catalog type. For the HIVE data catalog type, use the following syntax. The metadata-function
    parameter is required. The sdk-version parameter is optional and defaults to the currently supported version.
    metadata-function=lambda_arn, sdk-version=version_number For the LAMBDA data catalog type, use one of the following
    sets of required parameters, but not both. If you have one Lambda function that processes metadata and another for
    reading the actual data, use the follow"""


class UpdateDataCatalogInputDict(TypedDict):
    name: str
    type_: TypeUpdateDataCatalogInputOrStr
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
