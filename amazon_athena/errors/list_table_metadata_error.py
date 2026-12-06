from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTableMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTableMetadataError:
    def map(self, status_code: int, content: bytes) -> ListTableMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_table_metadata_error_mapper: Final[ErrorMapper[ListTableMetadataErrorBody]] = _ListTableMetadataError()
