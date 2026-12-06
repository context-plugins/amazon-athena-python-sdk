from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePreparedStatementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePreparedStatementError:
    def map(self, status_code: int, content: bytes) -> DeletePreparedStatementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_prepared_statement_error_mapper: Final[
    ErrorMapper[DeletePreparedStatementErrorBody]
] = _DeletePreparedStatementError()
