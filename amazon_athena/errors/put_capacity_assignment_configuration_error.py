from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutCapacityAssignmentConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutCapacityAssignmentConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutCapacityAssignmentConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_capacity_assignment_configuration_error_mapper: Final[
    ErrorMapper[PutCapacityAssignmentConfigurationErrorBody]
] = _PutCapacityAssignmentConfigurationError()
