from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCalculationExecutionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCalculationExecutionStatusError:
    def map(self, status_code: int, content: bytes) -> GetCalculationExecutionStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_calculation_execution_status_error_mapper: Final[
    ErrorMapper[GetCalculationExecutionStatusErrorBody]
] = _GetCalculationExecutionStatusError()
