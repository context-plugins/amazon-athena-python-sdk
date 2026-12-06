from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .tag_model import TagModel, TagModelDict


class CreateDataCatalogInput(SdkBaseModel):
    name: str = Field(alias="Name")
    r"""The name of the data catalog to create. The catalog name must be unique for the Amazon Web Services account and
    can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length
    constraint of 256 is reserved for use by Athena. For FEDERATED type the catalog name has following considerations
    and limits: The catalog name allows special characters such as _ , @ , \ , - . These characters are replaced with a
    hyphen (-) when creating the CFN Stack Name and with an underscore (_) when creating the Lambda Function and Glue
    Connection Name. The catalog name"""

    type_: TypeOrStr = Field(alias="Type")
    """The type of data catalog to create: LAMBDA for a federated catalog, GLUE for an Glue Data Catalog, and HIVE for
    an external Apache Hive metastore. FEDERATED is a federated catalog for which Athena creates the connection and the
    Lambda function for you based on the parameters that you pass. For FEDERATED type, we do not support IAM identity
    center."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the data catalog to be created."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """Specifies the Lambda function or functions to use for creating the data catalog. This is a mapping whose values
    depend on the catalog type. For the HIVE data catalog type, use the following syntax. The metadata-function
    parameter is required. The sdk-version parameter is optional and defaults to the currently supported version.
    metadata-function=lambda_arn, sdk-version=version_number For the LAMBDA data catalog type, use one of the following
    sets of required parameters, but not both. If you have one Lambda function that processes metadata and another for
    reading the actual data, use the follow"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of comma separated tags to add to the data catalog that is created. All the resources that are created by
    the CreateDataCatalog API operation with FEDERATED type will have the tag federated_athena_datacatalog="true". This
    includes the CFN Stack, Glue Connection, Athena DataCatalog, and all the resources created as part of the CFN Stack
    (Lambda Function, IAM policies/roles)."""


class CreateDataCatalogInputDict(TypedDict):
    name: str
    type_: TypeOrStr
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
    tags: NotRequired[list[TagModelDict]]
