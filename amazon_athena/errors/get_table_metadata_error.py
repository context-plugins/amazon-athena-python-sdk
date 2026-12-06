from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTableMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTableMetadataError:
    def map(self, status_code: int, content: bytes) -> GetTableMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_table_metadata_error_mapper: Final[ErrorMapper[GetTableMetadataErrorBody]] = _GetTableMetadataError()
