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
from ..errors.get_session_error import GetSessionErrorBody, get_session_error_mapper
from ..errors.list_sessions_error import ListSessionsErrorBody, list_sessions_error_mapper
from ..errors.start_session_error import StartSessionErrorBody, start_session_error_mapper
from ..models.enums.x_amz_target_amazon_athena_session_api import XAmzTargetAmazonAthenaSessionApiOrStr
from ..models.enums.x_amz_target_list_sessions import XAmzTargetListSessionsOrStr
from ..models.enums.x_amz_target_start_session import XAmzTargetStartSessionOrStr
from ..server.server import Server


class Session:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionWithRawResponse(client, server, auth)

    def get_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the full details of a previously created session, including the session status and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_session(x_amz_target, request_options=request_options))

    def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the sessions in a workgroup that are in an active state like CREATING, CREATED, IDLE, or BUSY. Newer
        sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_sessions(x_amz_target, request_options=request_options))

    def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a session for running calculations within a workgroup. The session is ready when it reaches an IDLE
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                SessionAlreadyExistsException; TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_session(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SessionWithRawResponse:
        return self._with_raw_response


class AsyncSession:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionWithRawResponse(client, server, auth)

    async def get_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the full details of a previously created session, including the session status and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_session(x_amz_target, request_options=request_options))

    async def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the sessions in a workgroup that are in an active state like CREATING, CREATED, IDLE, or BUSY. Newer
        sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_sessions(x_amz_target, request_options=request_options))

    async def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a session for running calculations within a workgroup. The session is ready when it reaches an IDLE
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                SessionAlreadyExistsException; TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_session(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSessionWithRawResponse:
        return self._with_raw_response


class SessionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionErrorBody]:
        """Gets the full details of a previously created session, including the session status and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSession"),
            headers=[
                param[XAmzTargetAmazonAthenaSessionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSessionsErrorBody]:
        """Lists the sessions in a workgroup that are in an active state like CREATING, CREATED, IDLE, or BUSY. Newer
        sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSessions"),
            headers=[
                param[XAmzTargetListSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartSessionErrorBody]:
        """Creates a session for running calculations within a workgroup. The session is ready when it reaches an IDLE
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSession"),
            headers=[
                param[XAmzTargetStartSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_session_error_mapper,
            request_options=request_options,
        )


class AsyncSessionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionErrorBody]:
        """Gets the full details of a previously created session, including the session status and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSession"),
            headers=[
                param[XAmzTargetAmazonAthenaSessionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    async def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSessionsErrorBody]:
        """Lists the sessions in a workgroup that are in an active state like CREATING, CREATED, IDLE, or BUSY. Newer
        sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSessions"),
            headers=[
                param[XAmzTargetListSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    async def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartSessionErrorBody]:
        """Creates a session for running calculations within a workgroup. The session is ready when it reaches an IDLE
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSession"),
            headers=[
                param[XAmzTargetStartSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_session_error_mapper,
            request_options=request_options,
        )
