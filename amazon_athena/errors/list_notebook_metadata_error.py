from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListNotebookMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListNotebookMetadataError:
    def map(self, status_code: int, content: bytes) -> ListNotebookMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_notebook_metadata_error_mapper: Final[ErrorMapper[ListNotebookMetadataErrorBody]] = _ListNotebookMetadataError()
