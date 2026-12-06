from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCalculationExecutionCodeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCalculationExecutionCodeError:
    def map(self, status_code: int, content: bytes) -> GetCalculationExecutionCodeErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_calculation_execution_code_error_mapper: Final[
    ErrorMapper[GetCalculationExecutionCodeErrorBody]
] = _GetCalculationExecutionCodeError()
