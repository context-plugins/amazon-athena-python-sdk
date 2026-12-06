from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeUpdateDataCatalogInput(str, Enum):
    """Specifies the type of data catalog to update. Specify LAMBDA for a federated catalog, HIVE for an external hive
    metastore, or GLUE for an Glue Data Catalog."""

    LAMBDA = "LAMBDA"
    GLUE = "GLUE"
    HIVE = "HIVE"
    FEDERATED = "FEDERATED"

    __str__ = str.__str__


TypeUpdateDataCatalogInputOrStr: TypeAlias = Annotated[
    TypeUpdateDataCatalogInput | str, open_enum_validator(TypeUpdateDataCatalogInput)
]
