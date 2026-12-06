from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportNotebookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportNotebookError:
    def map(self, status_code: int, content: bytes) -> ExportNotebookErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_notebook_error_mapper: Final[ErrorMapper[ExportNotebookErrorBody]] = _ExportNotebookError()
