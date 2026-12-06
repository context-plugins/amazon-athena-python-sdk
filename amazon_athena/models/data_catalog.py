from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type import ConnectionTypeOrStr
from .enums.status_amazon_athena_data_catalogs_api import StatusAmazonAthenaDataCatalogsApiOrStr
from .enums.type_data_catalog import TypeDataCatalogOrStr


class DataCatalog(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data catalog. The catalog name must be unique for the Amazon Web Services account and can use a
    maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length constraint of
    256 is reserved for use by Athena."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description of the data catalog."""

    type_: TypeDataCatalogOrStr = Field(alias="Type")
    """The type of data catalog to create: LAMBDA for a federated catalog, GLUE for an Glue Data Catalog, and HIVE for
    an external Apache Hive metastore. FEDERATED is a federated catalog for which Athena creates the connection and the
    Lambda function for you based on the parameters that you pass."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """Specifies the Lambda function or functions to use for the data catalog. This is a mapping whose values depend on
    the catalog type. For the HIVE data catalog type, use the following syntax. The metadata-function parameter is
    required. The sdk-version parameter is optional and defaults to the currently supported version.
    metadata-function=lambda_arn, sdk-version=version_number For the LAMBDA data catalog type, use one of the following
    sets of required parameters, but not both. If you have one Lambda function that processes metadata and another for
    reading the actual data, use the following synta"""

    status: Optional[StatusAmazonAthenaDataCatalogsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the creation or deletion of the data catalog. The LAMBDA, GLUE, and HIVE data catalog types are
    created synchronously. Their status is either CREATE_COMPLETE or CREATE_FAILED. The FEDERATED data catalog type is
    created asynchronously. Data catalog creation status: CREATE_IN_PROGRESS: Federated data catalog creation in
    progress. CREATE_COMPLETE: Data catalog creation complete. CREATE_FAILED: Data catalog could not be created.
    CREATE_FAILED_CLEANUP_IN_PROGRESS: Federated data catalog creation failed and is being removed.
    CREATE_FAILED_CLEANUP_COMPLETE: Federated data catalog creati"""

    connection_type: Optional[ConnectionTypeOrStr] = Field(default=UNSET, alias="ConnectionType")
    """The type of connection for a FEDERATED data catalog (for example, REDSHIFT, MYSQL, or SQLSERVER). For information
    about individual connectors, see Available data source connectors."""

    error: Optional[str] = Field(default=UNSET, alias="Error")
    """Text of the error that occurred during data catalog creation or deletion."""


class DataCatalogDict(TypedDict):
    name: str
    description: NotRequired[str]
    type_: TypeDataCatalogOrStr
    parameters: NotRequired[dict[str, str]]
    status: NotRequired[StatusAmazonAthenaDataCatalogsApiOrStr]
    connection_type: NotRequired[ConnectionTypeOrStr]
    error: NotRequired[str]
