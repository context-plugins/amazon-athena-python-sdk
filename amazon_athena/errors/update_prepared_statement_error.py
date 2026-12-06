from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePreparedStatementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePreparedStatementError:
    def map(self, status_code: int, content: bytes) -> UpdatePreparedStatementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_prepared_statement_error_mapper: Final[
    ErrorMapper[UpdatePreparedStatementErrorBody]
] = _UpdatePreparedStatementError()
