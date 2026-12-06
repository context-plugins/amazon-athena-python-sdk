from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteNamedQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteNamedQueryError:
    def map(self, status_code: int, content: bytes) -> DeleteNamedQueryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_named_query_error_mapper: Final[ErrorMapper[DeleteNamedQueryErrorBody]] = _DeleteNamedQueryError()
