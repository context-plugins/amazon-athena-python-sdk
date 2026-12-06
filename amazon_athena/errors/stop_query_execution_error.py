from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopQueryExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopQueryExecutionError:
    def map(self, status_code: int, content: bytes) -> StopQueryExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_query_execution_error_mapper: Final[ErrorMapper[StopQueryExecutionErrorBody]] = _StopQueryExecutionError()
