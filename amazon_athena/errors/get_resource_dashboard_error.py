from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetResourceDashboardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetResourceDashboardError:
    def map(self, status_code: int, content: bytes) -> GetResourceDashboardErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_resource_dashboard_error_mapper: Final[ErrorMapper[GetResourceDashboardErrorBody]] = _GetResourceDashboardError()
