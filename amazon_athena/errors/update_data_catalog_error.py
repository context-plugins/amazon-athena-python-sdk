from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDataCatalogErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDataCatalogError:
    def map(self, status_code: int, content: bytes) -> UpdateDataCatalogErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_data_catalog_error_mapper: Final[ErrorMapper[UpdateDataCatalogErrorBody]] = _UpdateDataCatalogError()
