from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelCapacityReservationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelCapacityReservationError:
    def map(self, status_code: int, content: bytes) -> CancelCapacityReservationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_capacity_reservation_error_mapper: Final[
    ErrorMapper[CancelCapacityReservationErrorBody]
] = _CancelCapacityReservationError()
