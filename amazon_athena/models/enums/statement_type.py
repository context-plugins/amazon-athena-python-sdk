from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatementType(str, Enum):
    """The type of query statement that was run. DDL indicates DDL query statements. DML indicates DML (Data
    Manipulation Language) query statements, such as CREATE TABLE AS SELECT. UTILITY indicates query statements other
    than DDL and DML, such as SHOW CREATE TABLE, EXPLAIN, DESCRIBE, or SHOW TABLES."""

    DDL = "DDL"
    DML = "DML"
    UTILITY = "UTILITY"

    __str__ = str.__str__


StatementTypeOrStr: TypeAlias = Annotated[StatementType | str, open_enum_validator(StatementType)]
