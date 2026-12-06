from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateWorkGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateWorkGroupError:
    def map(self, status_code: int, content: bytes) -> CreateWorkGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_work_group_error_mapper: Final[ErrorMapper[CreateWorkGroupErrorBody]] = _CreateWorkGroupError()
