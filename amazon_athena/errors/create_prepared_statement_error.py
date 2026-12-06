from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePreparedStatementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePreparedStatementError:
    def map(self, status_code: int, content: bytes) -> CreatePreparedStatementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_prepared_statement_error_mapper: Final[
    ErrorMapper[CreatePreparedStatementErrorBody]
] = _CreatePreparedStatementError()
