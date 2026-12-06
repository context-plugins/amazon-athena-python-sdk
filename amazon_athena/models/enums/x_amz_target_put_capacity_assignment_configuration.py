from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutCapacityAssignmentConfiguration(str, Enum):
    AMAZON_ATHENA_PUT_CAPACITY_ASSIGNMENT_CONFIGURATION = "AmazonAthena.PutCapacityAssignmentConfiguration"

    __str__ = str.__str__


XAmzTargetPutCapacityAssignmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutCapacityAssignmentConfiguration | str,
    open_enum_validator(XAmzTargetPutCapacityAssignmentConfiguration),
]
