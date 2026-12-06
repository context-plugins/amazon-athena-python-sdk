from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePresignedNotebookUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePresignedNotebookUrlError:
    def map(self, status_code: int, content: bytes) -> CreatePresignedNotebookUrlErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_presigned_notebook_url_error_mapper: Final[
    ErrorMapper[CreatePresignedNotebookUrlErrorBody]
] = _CreatePresignedNotebookUrlError()
