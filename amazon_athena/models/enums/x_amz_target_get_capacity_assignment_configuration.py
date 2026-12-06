from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCapacityAssignmentConfiguration(str, Enum):
    AMAZON_ATHENA_GET_CAPACITY_ASSIGNMENT_CONFIGURATION = "AmazonAthena.GetCapacityAssignmentConfiguration"

    __str__ = str.__str__


XAmzTargetGetCapacityAssignmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetCapacityAssignmentConfiguration | str,
    open_enum_validator(XAmzTargetGetCapacityAssignmentConfiguration),
]
