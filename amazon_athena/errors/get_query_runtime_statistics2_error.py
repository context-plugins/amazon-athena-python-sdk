from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetQueryRuntimeStatistics2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetQueryRuntimeStatistics2Error:
    def map(self, status_code: int, content: bytes) -> GetQueryRuntimeStatistics2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_query_runtime_statistics2_error_mapper: Final[
    ErrorMapper[GetQueryRuntimeStatistics2ErrorBody]
] = _GetQueryRuntimeStatistics2Error()
