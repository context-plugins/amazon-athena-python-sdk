from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDatabasesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDatabasesError:
    def map(self, status_code: int, content: bytes) -> ListDatabasesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_databases_error_mapper: Final[ErrorMapper[ListDatabasesErrorBody]] = _ListDatabasesError()
