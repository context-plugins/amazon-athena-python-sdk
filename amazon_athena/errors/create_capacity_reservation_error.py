from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCapacityReservationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCapacityReservationError:
    def map(self, status_code: int, content: bytes) -> CreateCapacityReservationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_capacity_reservation_error_mapper: Final[
    ErrorMapper[CreateCapacityReservationErrorBody]
] = _CreateCapacityReservationError()
