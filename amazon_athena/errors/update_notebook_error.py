from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateNotebookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateNotebookError:
    def map(self, status_code: int, content: bytes) -> UpdateNotebookErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_notebook_error_mapper: Final[ErrorMapper[UpdateNotebookErrorBody]] = _UpdateNotebookError()
