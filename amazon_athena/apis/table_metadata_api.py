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
from ..errors.get_table_metadata_error import GetTableMetadataErrorBody, get_table_metadata_error_mapper
from ..errors.list_table_metadata_error import ListTableMetadataErrorBody, list_table_metadata_error_mapper
from ..models.enums.x_amz_target_amazon_athena_table_metadata_api import XAmzTargetAmazonAthenaTableMetadataApiOrStr
from ..models.enums.x_amz_target_list_table_metadata import XAmzTargetListTableMetadataOrStr
from ..server.server import Server


class TableMetadataApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TableMetadataApiWithRawResponse(client, server, auth)

    def get_table_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table metadata for the specified catalog, database, and table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_table_metadata(x_amz_target, request_options=request_options))

    def list_table_metadata(
        self, x_amz_target: XAmzTargetListTableMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the metadata for the tables in the specified data catalog database.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_table_metadata(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TableMetadataApiWithRawResponse:
        return self._with_raw_response


class AsyncTableMetadataApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTableMetadataApiWithRawResponse(client, server, auth)

    async def get_table_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table metadata for the specified catalog, database, and table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_table_metadata(x_amz_target, request_options=request_options))

    async def list_table_metadata(
        self,
        x_amz_target: XAmzTargetListTableMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the metadata for the tables in the specified data catalog database.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; MetadataException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_table_metadata(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTableMetadataApiWithRawResponse:
        return self._with_raw_response


class TableMetadataApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_table_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTableMetadataErrorBody]:
        """Returns table metadata for the specified catalog, database, and table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTableMetadata"),
            headers=[
                param[XAmzTargetAmazonAthenaTableMetadataApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_table_metadata_error_mapper,
            request_options=request_options,
        )

    def list_table_metadata(
        self, x_amz_target: XAmzTargetListTableMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTableMetadataErrorBody]:
        """Lists the metadata for the tables in the specified data catalog database.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTableMetadata"),
            headers=[
                param[XAmzTargetListTableMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_table_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncTableMetadataApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_table_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTableMetadataErrorBody]:
        """Returns table metadata for the specified catalog, database, and table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTableMetadata"),
            headers=[
                param[XAmzTargetAmazonAthenaTableMetadataApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_table_metadata_error_mapper,
            request_options=request_options,
        )

    async def list_table_metadata(
        self,
        x_amz_target: XAmzTargetListTableMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTableMetadataErrorBody]:
        """Lists the metadata for the tables in the specified data catalog database.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTableMetadata"),
            headers=[
                param[XAmzTargetListTableMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_table_metadata_error_mapper,
            request_options=request_options,
        )
