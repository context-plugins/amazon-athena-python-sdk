from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetNamedQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetNamedQueryError:
    def map(self, status_code: int, content: bytes) -> BatchGetNamedQueryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_named_query_error_mapper: Final[ErrorMapper[BatchGetNamedQueryErrorBody]] = _BatchGetNamedQueryError()
