from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportNotebookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportNotebookError:
    def map(self, status_code: int, content: bytes) -> ImportNotebookErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_notebook_error_mapper: Final[ErrorMapper[ImportNotebookErrorBody]] = _ImportNotebookError()
