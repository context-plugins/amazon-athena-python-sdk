from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The type of connection for a FEDERATED data catalog (for example, REDSHIFT, MYSQL, or SQLSERVER). For information
    about individual connectors, see Available data source connectors."""

    DYNAMODB = "DYNAMODB"
    MYSQL = "MYSQL"
    POSTGRESQL = "POSTGRESQL"
    REDSHIFT = "REDSHIFT"
    ORACLE = "ORACLE"
    SYNAPSE = "SYNAPSE"
    SQLSERVER = "SQLSERVER"
    DB2 = "DB2"
    OPENSEARCH = "OPENSEARCH"
    BIGQUERY = "BIGQUERY"
    GOOGLECLOUDSTORAGE = "GOOGLECLOUDSTORAGE"
    HBASE = "HBASE"
    DOCUMENTDB = "DOCUMENTDB"
    CMDB = "CMDB"
    TPCDS = "TPCDS"
    TIMESTREAM = "TIMESTREAM"
    SAPHANA = "SAPHANA"
    SNOWFLAKE = "SNOWFLAKE"
    DATALAKEGEN2 = "DATALAKEGEN2"
    DB2_AS400 = "DB2AS400"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
