from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateCapacityReservationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateCapacityReservationError:
    def map(self, status_code: int, content: bytes) -> UpdateCapacityReservationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_capacity_reservation_error_mapper: Final[
    ErrorMapper[UpdateCapacityReservationErrorBody]
] = _UpdateCapacityReservationError()
