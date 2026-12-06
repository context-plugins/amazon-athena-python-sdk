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
from ..errors.get_notebook_metadata_error import GetNotebookMetadataErrorBody, get_notebook_metadata_error_mapper
from ..errors.list_notebook_metadata_error import ListNotebookMetadataErrorBody, list_notebook_metadata_error_mapper
from ..errors.update_notebook_metadata_error import (
    UpdateNotebookMetadataErrorBody,
    update_notebook_metadata_error_mapper,
)
from ..models.enums.x_amz_target_amazon_athena_notebook_metadata_api import (
    XAmzTargetAmazonAthenaNotebookMetadataApiOrStr,
)
from ..models.enums.x_amz_target_list_notebook_metadata import XAmzTargetListNotebookMetadataOrStr
from ..models.enums.x_amz_target_update_notebook_metadata import XAmzTargetUpdateNotebookMetadataOrStr
from ..server.server import Server


class NotebookMetadataApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotebookMetadataApiWithRawResponse(client, server, auth)

    def get_notebook_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves notebook metadata for the specified notebook ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_notebook_metadata(x_amz_target, request_options=request_options))

    def list_notebook_metadata(
        self, x_amz_target: XAmzTargetListNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays the notebook files for the specified workgroup in paginated format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_notebook_metadata(x_amz_target, request_options=request_options))

    def update_notebook_metadata(
        self,
        x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the metadata for a notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_notebook_metadata(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NotebookMetadataApiWithRawResponse:
        return self._with_raw_response


class AsyncNotebookMetadataApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotebookMetadataApiWithRawResponse(client, server, auth)

    async def get_notebook_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves notebook metadata for the specified notebook ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_notebook_metadata(x_amz_target, request_options=request_options)
        )

    async def list_notebook_metadata(
        self,
        x_amz_target: XAmzTargetListNotebookMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays the notebook files for the specified workgroup in paginated format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_notebook_metadata(x_amz_target, request_options=request_options)
        )

    async def update_notebook_metadata(
        self,
        x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the metadata for a notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_notebook_metadata(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNotebookMetadataApiWithRawResponse:
        return self._with_raw_response


class NotebookMetadataApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_notebook_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetNotebookMetadataErrorBody]:
        """Retrieves notebook metadata for the specified notebook ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNotebookMetadata"),
            headers=[
                param[XAmzTargetAmazonAthenaNotebookMetadataApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_notebook_metadata_error_mapper,
            request_options=request_options,
        )

    def list_notebook_metadata(
        self, x_amz_target: XAmzTargetListNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNotebookMetadataErrorBody]:
        """Displays the notebook files for the specified workgroup in paginated format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNotebookMetadata"),
            headers=[
                param[XAmzTargetListNotebookMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_notebook_metadata_error_mapper,
            request_options=request_options,
        )

    def update_notebook_metadata(
        self,
        x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNotebookMetadataErrorBody]:
        """Updates the metadata for a notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNotebookMetadata"),
            headers=[
                param[XAmzTargetUpdateNotebookMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_notebook_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncNotebookMetadataApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_notebook_metadata(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetNotebookMetadataErrorBody]:
        """Retrieves notebook metadata for the specified notebook ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNotebookMetadata"),
            headers=[
                param[XAmzTargetAmazonAthenaNotebookMetadataApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_notebook_metadata_error_mapper,
            request_options=request_options,
        )

    async def list_notebook_metadata(
        self,
        x_amz_target: XAmzTargetListNotebookMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListNotebookMetadataErrorBody]:
        """Displays the notebook files for the specified workgroup in paginated format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNotebookMetadata"),
            headers=[
                param[XAmzTargetListNotebookMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_notebook_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_notebook_metadata(
        self,
        x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNotebookMetadataErrorBody]:
        """Updates the metadata for a notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNotebookMetadata"),
            headers=[
                param[XAmzTargetUpdateNotebookMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_notebook_metadata_error_mapper,
            request_options=request_options,
        )
