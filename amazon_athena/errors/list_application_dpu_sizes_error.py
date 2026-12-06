from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationDpuSizesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationDpuSizesError:
    def map(self, status_code: int, content: bytes) -> ListApplicationDpuSizesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_dpu_sizes_error_mapper: Final[
    ErrorMapper[ListApplicationDpuSizesErrorBody]
] = _ListApplicationDpuSizesError()
