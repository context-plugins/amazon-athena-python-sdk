from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateNotebookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateNotebookError:
    def map(self, status_code: int, content: bytes) -> CreateNotebookErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_notebook_error_mapper: Final[ErrorMapper[CreateNotebookErrorBody]] = _CreateNotebookError()
