from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPreparedStatementsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPreparedStatementsError:
    def map(self, status_code: int, content: bytes) -> ListPreparedStatementsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_prepared_statements_error_mapper: Final[
    ErrorMapper[ListPreparedStatementsErrorBody]
] = _ListPreparedStatementsError()
