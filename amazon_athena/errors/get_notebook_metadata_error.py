from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetNotebookMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetNotebookMetadataError:
    def map(self, status_code: int, content: bytes) -> GetNotebookMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_notebook_metadata_error_mapper: Final[ErrorMapper[GetNotebookMetadataErrorBody]] = _GetNotebookMetadataError()
