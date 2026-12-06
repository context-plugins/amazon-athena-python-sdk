from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCapacityReservationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCapacityReservationsError:
    def map(self, status_code: int, content: bytes) -> ListCapacityReservationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_capacity_reservations_error_mapper: Final[
    ErrorMapper[ListCapacityReservationsErrorBody]
] = _ListCapacityReservationsError()
