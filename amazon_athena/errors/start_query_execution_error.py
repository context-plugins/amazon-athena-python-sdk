from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartQueryExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartQueryExecutionError:
    def map(self, status_code: int, content: bytes) -> StartQueryExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_query_execution_error_mapper: Final[ErrorMapper[StartQueryExecutionErrorBody]] = _StartQueryExecutionError()
