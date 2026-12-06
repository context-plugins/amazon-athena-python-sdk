from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetQueryResults2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetQueryResults2Error:
    def map(self, status_code: int, content: bytes) -> GetQueryResults2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_query_results2_error_mapper: Final[ErrorMapper[GetQueryResults2ErrorBody]] = _GetQueryResults2Error()
