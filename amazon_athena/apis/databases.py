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
from ..errors.get_database_error import GetDatabaseErrorBody, get_database_error_mapper
from ..errors.list_databases_error import ListDatabasesErrorBody, list_databases_error_mapper
from ..models.enums.x_amz_target_amazon_athena_databases_api import XAmzTargetAmazonAthenaDatabasesApiOrStr
from ..models.enums.x_amz_target_list_databases import XAmzTargetListDatabasesOrStr
from ..server.server import Server


class Databases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatabasesWithRawResponse(client, server, auth)

    def get_database(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a database object for the specified database and data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_database(x_amz_target, request_options=request_options))

    def list_databases(
        self, x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the databases in the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_databases(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DatabasesWithRawResponse:
        return self._with_raw_response


class AsyncDatabases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatabasesWithRawResponse(client, server, auth)

    async def get_database(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a database object for the specified database and data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_database(x_amz_target, request_options=request_options))

    async def list_databases(
        self, x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the databases in the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_databases(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDatabasesWithRawResponse:
        return self._with_raw_response


class DatabasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_database(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDatabaseErrorBody]:
        """Returns a database object for the specified database and data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDatabase"),
            headers=[
                param[XAmzTargetAmazonAthenaDatabasesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_database_error_mapper,
            request_options=request_options,
        )

    def list_databases(
        self, x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDatabasesErrorBody]:
        """Lists the databases in the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDatabases"),
            headers=[
                param[XAmzTargetListDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_databases_error_mapper,
            request_options=request_options,
        )


class AsyncDatabasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_database(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDatabaseErrorBody]:
        """Returns a database object for the specified database and data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDatabase"),
            headers=[
                param[XAmzTargetAmazonAthenaDatabasesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_database_error_mapper,
            request_options=request_options,
        )

    async def list_databases(
        self, x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDatabasesErrorBody]:
        """Lists the databases in the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDatabases"),
            headers=[
                param[XAmzTargetListDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_databases_error_mapper,
            request_options=request_options,
        )
