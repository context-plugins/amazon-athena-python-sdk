from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetQueryRuntimeStatisticsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetQueryRuntimeStatisticsError:
    def map(self, status_code: int, content: bytes) -> GetQueryRuntimeStatisticsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_query_runtime_statistics_error_mapper: Final[
    ErrorMapper[GetQueryRuntimeStatisticsErrorBody]
] = _GetQueryRuntimeStatisticsError()
