from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteNotebookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteNotebookError:
    def map(self, status_code: int, content: bytes) -> DeleteNotebookErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_notebook_error_mapper: Final[ErrorMapper[DeleteNotebookErrorBody]] = _DeleteNotebookError()
