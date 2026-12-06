from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListExecutorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListExecutorsError:
    def map(self, status_code: int, content: bytes) -> ListExecutorsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_executors_error_mapper: Final[ErrorMapper[ListExecutorsErrorBody]] = _ListExecutorsError()
