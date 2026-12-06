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
from ..errors.get_calculation_execution_error import (
    GetCalculationExecutionErrorBody,
    get_calculation_execution_error_mapper,
)
from ..errors.list_calculation_executions_error import (
    ListCalculationExecutionsErrorBody,
    list_calculation_executions_error_mapper,
)
from ..errors.start_calculation_execution_error import (
    StartCalculationExecutionErrorBody,
    start_calculation_execution_error_mapper,
)
from ..errors.stop_calculation_execution_error import (
    StopCalculationExecutionErrorBody,
    stop_calculation_execution_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_list_calculation_executions import XAmzTargetListCalculationExecutionsOrStr
from ..models.enums.x_amz_target_start_calculation_execution import XAmzTargetStartCalculationExecutionOrStr
from ..models.enums.x_amz_target_stop_calculation_execution import XAmzTargetStopCalculationExecutionOrStr
from ..server.server import Server


class CalculationExecution:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalculationExecutionWithRawResponse(client, server, auth)

    def get_calculation_execution(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a previously submitted calculation execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_calculation_execution(x_amz_target, request_options=request_options))

    def list_calculation_executions(
        self,
        x_amz_target: XAmzTargetListCalculationExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the calculations that have been submitted to a session in descending order. Newer calculations are
        listed first; older calculations are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_calculation_executions(x_amz_target, request_options=request_options)
        )

    def start_calculation_execution(
        self,
        x_amz_target: XAmzTargetStartCalculationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Submits calculations for execution within a session. You can supply the code to run as an inline code block
        within the request. The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the
        CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is
        deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.start_calculation_execution(x_amz_target, request_options=request_options)
        )

    def stop_calculation_execution(
        self,
        x_amz_target: XAmzTargetStopCalculationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests the cancellation of a calculation. A StopCalculationExecution call on a calculation that is already
        in a terminal state (for example, STOPPED, FAILED, or COMPLETED) succeeds but has no effect. Cancelling a
        calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its
        completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider
        terminating the session in which the calculation is running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_calculation_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CalculationExecutionWithRawResponse:
        return self._with_raw_response


class AsyncCalculationExecution:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalculationExecutionWithRawResponse(client, server, auth)

    async def get_calculation_execution(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes a previously submitted calculation execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_calculation_execution(x_amz_target, request_options=request_options)
        )

    async def list_calculation_executions(
        self,
        x_amz_target: XAmzTargetListCalculationExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the calculations that have been submitted to a session in descending order. Newer calculations are
        listed first; older calculations are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_calculation_executions(x_amz_target, request_options=request_options)
        )

    async def start_calculation_execution(
        self,
        x_amz_target: XAmzTargetStartCalculationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Submits calculations for execution within a session. You can supply the code to run as an inline code block
        within the request. The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the
        CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is
        deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_calculation_execution(x_amz_target, request_options=request_options)
        )

    async def stop_calculation_execution(
        self,
        x_amz_target: XAmzTargetStopCalculationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests the cancellation of a calculation. A StopCalculationExecution call on a calculation that is already
        in a terminal state (for example, STOPPED, FAILED, or COMPLETED) succeeds but has no effect. Cancelling a
        calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its
        completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider
        terminating the session in which the calculation is running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_calculation_execution(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCalculationExecutionWithRawResponse:
        return self._with_raw_response


class CalculationExecutionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_calculation_execution(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCalculationExecutionErrorBody]:
        """Describes a previously submitted calculation execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecution"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_calculation_execution_error_mapper,
            request_options=request_options,
        )

    def list_calculation_executions(
        self,
        x_amz_target: XAmzTargetListCalculationExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCalculationExecutionsErrorBody]:
        """Lists the calculations that have been submitted to a session in descending order. Newer calculations are
        listed first; older calculations are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCalculationExecutions"),
            headers=[
                param[XAmzTargetListCalculationExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_calculation_executions_error_mapper,
            request_options=request_options,
        )

    def start_calculation_execution(
        self,
        x_amz_target: XAmzTargetStartCalculationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCalculationExecutionErrorBody]:
        """Submits calculations for execution within a session. You can supply the code to run as an inline code block
        within the request. The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the
        CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is
        deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCalculationExecution"),
            headers=[
                param[XAmzTargetStartCalculationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_calculation_execution_error_mapper,
            request_options=request_options,
        )

    def stop_calculation_execution(
        self,
        x_amz_target: XAmzTargetStopCalculationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopCalculationExecutionErrorBody]:
        """Requests the cancellation of a calculation. A StopCalculationExecution call on a calculation that is already
        in a terminal state (for example, STOPPED, FAILED, or COMPLETED) succeeds but has no effect. Cancelling a
        calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its
        completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider
        terminating the session in which the calculation is running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopCalculationExecution"),
            headers=[
                param[XAmzTargetStopCalculationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_calculation_execution_error_mapper,
            request_options=request_options,
        )


class AsyncCalculationExecutionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_calculation_execution(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCalculationExecutionErrorBody]:
        """Describes a previously submitted calculation execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecution"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_calculation_execution_error_mapper,
            request_options=request_options,
        )

    async def list_calculation_executions(
        self,
        x_amz_target: XAmzTargetListCalculationExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCalculationExecutionsErrorBody]:
        """Lists the calculations that have been submitted to a session in descending order. Newer calculations are
        listed first; older calculations are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCalculationExecutions"),
            headers=[
                param[XAmzTargetListCalculationExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_calculation_executions_error_mapper,
            request_options=request_options,
        )

    async def start_calculation_execution(
        self,
        x_amz_target: XAmzTargetStartCalculationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCalculationExecutionErrorBody]:
        """Submits calculations for execution within a session. You can supply the code to run as an inline code block
        within the request. The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the
        CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is
        deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCalculationExecution"),
            headers=[
                param[XAmzTargetStartCalculationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_calculation_execution_error_mapper,
            request_options=request_options,
        )

    async def stop_calculation_execution(
        self,
        x_amz_target: XAmzTargetStopCalculationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopCalculationExecutionErrorBody]:
        """Requests the cancellation of a calculation. A StopCalculationExecution call on a calculation that is already
        in a terminal state (for example, STOPPED, FAILED, or COMPLETED) succeeds but has no effect. Cancelling a
        calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its
        completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider
        terminating the session in which the calculation is running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopCalculationExecution"),
            headers=[
                param[XAmzTargetStopCalculationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_calculation_execution_error_mapper,
            request_options=request_options,
        )
