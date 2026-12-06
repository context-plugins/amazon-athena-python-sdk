from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListQueryExecutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListQueryExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListQueryExecutionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_query_executions_error_mapper: Final[ErrorMapper[ListQueryExecutionsErrorBody]] = _ListQueryExecutionsError()
