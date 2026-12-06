from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSessionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSessionStatusError:
    def map(self, status_code: int, content: bytes) -> GetSessionStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_session_status_error_mapper: Final[ErrorMapper[GetSessionStatusErrorBody]] = _GetSessionStatusError()
