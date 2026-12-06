from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSystemTableConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSystemTableConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetSystemTableConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_system_table_configuration_error_mapper: Final[
    ErrorMapper[GetSystemTableConfigurationErrorBody]
] = _GetSystemTableConfigurationError()
