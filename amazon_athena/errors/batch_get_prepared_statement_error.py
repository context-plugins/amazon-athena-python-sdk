from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetPreparedStatementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetPreparedStatementError:
    def map(self, status_code: int, content: bytes) -> BatchGetPreparedStatementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_prepared_statement_error_mapper: Final[
    ErrorMapper[BatchGetPreparedStatementErrorBody]
] = _BatchGetPreparedStatementError()
