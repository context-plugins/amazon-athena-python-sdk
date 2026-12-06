from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWorkGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWorkGroupsError:
    def map(self, status_code: int, content: bytes) -> ListWorkGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_work_groups_error_mapper: Final[ErrorMapper[ListWorkGroupsErrorBody]] = _ListWorkGroupsError()
