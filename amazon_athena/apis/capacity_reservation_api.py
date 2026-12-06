from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.cancel_capacity_reservation_error import (
    CancelCapacityReservationErrorBody,
    cancel_capacity_reservation_error_mapper,
)
from ..errors.create_capacity_reservation_error import (
    CreateCapacityReservationErrorBody,
    create_capacity_reservation_error_mapper,
)
from ..errors.delete_capacity_reservation_error import (
    DeleteCapacityReservationErrorBody,
    delete_capacity_reservation_error_mapper,
)
from ..errors.get_capacity_reservation_error import (
    GetCapacityReservationErrorBody,
    get_capacity_reservation_error_mapper,
)
from ..errors.list_capacity_reservations_error import (
    ListCapacityReservationsErrorBody,
    list_capacity_reservations_error_mapper,
)
from ..errors.update_capacity_reservation_error import (
    UpdateCapacityReservationErrorBody,
    update_capacity_reservation_error_mapper,
)
from ..models.enums.x_amz_target_amazon_athena_capacity_reservation_api import (
    XAmzTargetAmazonAthenaCapacityReservationApiOrStr,
)
from ..models.enums.x_amz_target_create_capacity_reservation import XAmzTargetCreateCapacityReservationOrStr
from ..models.enums.x_amz_target_delete_capacity_reservation import XAmzTargetDeleteCapacityReservationOrStr
from ..models.enums.x_amz_target_get_capacity_reservation import XAmzTargetGetCapacityReservationOrStr
from ..models.enums.x_amz_target_list_capacity_reservations import XAmzTargetListCapacityReservationsOrStr
from ..models.enums.x_amz_target_update_capacity_reservation import XAmzTargetUpdateCapacityReservationOrStr
from ..server.server import Server


class CapacityReservationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityReservationApiWithRawResponse(client, server, auth)

    def cancel_capacity_reservation(
        self,
        x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and
        will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation
        that has been cancelled, but you can refer to its tags and view it for historical reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cancel_capacity_reservation(x_amz_target, request_options=request_options)
        )

    def create_capacity_reservation(
        self,
        x_amz_target: XAmzTargetCreateCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a capacity reservation with the specified name and number of requested data processing units.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_capacity_reservation(x_amz_target, request_options=request_options)
        )

    def delete_capacity_reservation(
        self,
        x_amz_target: XAmzTargetDeleteCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted
        reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A
        deleted reservation cannot be called by GetCapacityReservation, and deleted reservations do not appear in the
        output of ListCapacityReservations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_capacity_reservation(x_amz_target, request_options=request_options)
        )

    def get_capacity_reservation(
        self,
        x_amz_target: XAmzTargetGetCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_capacity_reservation(x_amz_target, request_options=request_options))

    def list_capacity_reservations(
        self,
        x_amz_target: XAmzTargetListCapacityReservationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the capacity reservations for the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_capacity_reservations(x_amz_target, request_options=request_options))

    def update_capacity_reservation(
        self,
        x_amz_target: XAmzTargetUpdateCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the number of requested data processing units for the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_capacity_reservation(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CapacityReservationApiWithRawResponse:
        return self._with_raw_response


class AsyncCapacityReservationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityReservationApiWithRawResponse(client, server, auth)

    async def cancel_capacity_reservation(
        self,
        x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and
        will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation
        that has been cancelled, but you can refer to its tags and view it for historical reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_capacity_reservation(x_amz_target, request_options=request_options)
        )

    async def create_capacity_reservation(
        self,
        x_amz_target: XAmzTargetCreateCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a capacity reservation with the specified name and number of requested data processing units.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_reservation(x_amz_target, request_options=request_options)
        )

    async def delete_capacity_reservation(
        self,
        x_amz_target: XAmzTargetDeleteCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted
        reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A
        deleted reservation cannot be called by GetCapacityReservation, and deleted reservations do not appear in the
        output of ListCapacityReservations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_capacity_reservation(x_amz_target, request_options=request_options)
        )

    async def get_capacity_reservation(
        self,
        x_amz_target: XAmzTargetGetCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_capacity_reservation(x_amz_target, request_options=request_options)
        )

    async def list_capacity_reservations(
        self,
        x_amz_target: XAmzTargetListCapacityReservationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the capacity reservations for the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_capacity_reservations(x_amz_target, request_options=request_options)
        )

    async def update_capacity_reservation(
        self,
        x_amz_target: XAmzTargetUpdateCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the number of requested data processing units for the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_capacity_reservation(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCapacityReservationApiWithRawResponse:
        return self._with_raw_response


class CapacityReservationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_capacity_reservation(
        self,
        x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelCapacityReservationErrorBody]:
        """Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and
        will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation
        that has been cancelled, but you can refer to its tags and view it for historical reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelCapacityReservation"),
            headers=[
                param[XAmzTargetAmazonAthenaCapacityReservationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def create_capacity_reservation(
        self,
        x_amz_target: XAmzTargetCreateCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCapacityReservationErrorBody]:
        """Creates a capacity reservation with the specified name and number of requested data processing units.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapacityReservation"),
            headers=[
                param[XAmzTargetCreateCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def delete_capacity_reservation(
        self,
        x_amz_target: XAmzTargetDeleteCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCapacityReservationErrorBody]:
        """Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted
        reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A
        deleted reservation cannot be called by GetCapacityReservation, and deleted reservations do not appear in the
        output of ListCapacityReservations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapacityReservation"),
            headers=[
                param[XAmzTargetDeleteCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def get_capacity_reservation(
        self,
        x_amz_target: XAmzTargetGetCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCapacityReservationErrorBody]:
        """Returns information about the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapacityReservation"),
            headers=[
                param[XAmzTargetGetCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def list_capacity_reservations(
        self,
        x_amz_target: XAmzTargetListCapacityReservationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCapacityReservationsErrorBody]:
        """Lists the capacity reservations for the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCapacityReservations"),
            headers=[
                param[XAmzTargetListCapacityReservationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_capacity_reservations_error_mapper,
            request_options=request_options,
        )

    def update_capacity_reservation(
        self,
        x_amz_target: XAmzTargetUpdateCapacityReservationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCapacityReservationErrorBody]:
        """Updates the number of requested data processing units for the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapacityReservation"),
            headers=[
                param[XAmzTargetUpdateCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_capacity_reservation_error_mapper,
            request_options=request_options,
        )


class AsyncCapacityReservationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_capacity_reservation(
        self,
        x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelCapacityReservationErrorBody]:
        """Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and
        will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation
        that has been cancelled, but you can refer to its tags and view it for historical reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelCapacityReservation"),
            headers=[
                param[XAmzTargetAmazonAthenaCapacityReservationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def create_capacity_reservation(
        self,
        x_amz_target: XAmzTargetCreateCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCapacityReservationErrorBody]:
        """Creates a capacity reservation with the specified name and number of requested data processing units.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapacityReservation"),
            headers=[
                param[XAmzTargetCreateCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def delete_capacity_reservation(
        self,
        x_amz_target: XAmzTargetDeleteCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCapacityReservationErrorBody]:
        """Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted
        reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A
        deleted reservation cannot be called by GetCapacityReservation, and deleted reservations do not appear in the
        output of ListCapacityReservations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapacityReservation"),
            headers=[
                param[XAmzTargetDeleteCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def get_capacity_reservation(
        self,
        x_amz_target: XAmzTargetGetCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCapacityReservationErrorBody]:
        """Returns information about the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapacityReservation"),
            headers=[
                param[XAmzTargetGetCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def list_capacity_reservations(
        self,
        x_amz_target: XAmzTargetListCapacityReservationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCapacityReservationsErrorBody]:
        """Lists the capacity reservations for the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCapacityReservations"),
            headers=[
                param[XAmzTargetListCapacityReservationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_capacity_reservations_error_mapper,
            request_options=request_options,
        )

    async def update_capacity_reservation(
        self,
        x_amz_target: XAmzTargetUpdateCapacityReservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCapacityReservationErrorBody]:
        """Updates the number of requested data processing units for the capacity reservation with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapacityReservation"),
            headers=[
                param[XAmzTargetUpdateCapacityReservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_capacity_reservation_error_mapper,
            request_options=request_options,
        )
