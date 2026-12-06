from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDataCatalog(str, Enum):
    """The type of data catalog to create: LAMBDA for a federated catalog, GLUE for an Glue Data Catalog, and HIVE for
    an external Apache Hive metastore. FEDERATED is a federated catalog for which Athena creates the connection and the
    Lambda function for you based on the parameters that you pass."""

    LAMBDA = "LAMBDA"
    GLUE = "GLUE"
    HIVE = "HIVE"
    FEDERATED = "FEDERATED"

    __str__ = str.__str__


TypeDataCatalogOrStr: TypeAlias = Annotated[TypeDataCatalog | str, open_enum_validator(TypeDataCatalog)]
