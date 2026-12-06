from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSystemTableStatusesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSystemTableStatusesError:
    def map(self, status_code: int, content: bytes) -> ListSystemTableStatusesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_system_table_statuses_error_mapper: Final[
    ErrorMapper[ListSystemTableStatusesErrorBody]
] = _ListSystemTableStatusesError()
