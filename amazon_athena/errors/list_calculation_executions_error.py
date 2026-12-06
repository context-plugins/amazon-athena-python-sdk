from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCalculationExecutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCalculationExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListCalculationExecutionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_calculation_executions_error_mapper: Final[
    ErrorMapper[ListCalculationExecutionsErrorBody]
] = _ListCalculationExecutionsError()
