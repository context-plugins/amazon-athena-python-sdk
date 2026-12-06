from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDataCatalogsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDataCatalogsError:
    def map(self, status_code: int, content: bytes) -> ListDataCatalogsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_data_catalogs_error_mapper: Final[ErrorMapper[ListDataCatalogsErrorBody]] = _ListDataCatalogsError()
