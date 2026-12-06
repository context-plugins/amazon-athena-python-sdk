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
from ..errors.create_data_catalog_error import CreateDataCatalogErrorBody, create_data_catalog_error_mapper
from ..errors.delete_data_catalog_error import DeleteDataCatalogErrorBody, delete_data_catalog_error_mapper
from ..errors.get_data_catalog_error import GetDataCatalogErrorBody, get_data_catalog_error_mapper
from ..errors.list_data_catalogs_error import ListDataCatalogsErrorBody, list_data_catalogs_error_mapper
from ..errors.update_data_catalog_error import UpdateDataCatalogErrorBody, update_data_catalog_error_mapper
from ..models.enums.x_amz_target_amazon_athena_data_catalogs_api import XAmzTargetAmazonAthenaDataCatalogsApiOrStr
from ..models.enums.x_amz_target_delete_data_catalog import XAmzTargetDeleteDataCatalogOrStr
from ..models.enums.x_amz_target_get_data_catalog import XAmzTargetGetDataCatalogOrStr
from ..models.enums.x_amz_target_list_data_catalogs import XAmzTargetListDataCatalogsOrStr
from ..models.enums.x_amz_target_update_data_catalog import XAmzTargetUpdateDataCatalogOrStr
from ..server.server import Server


class DataCatalogs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataCatalogsWithRawResponse(client, server, auth)

    def create_data_catalog(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to
        all users of the same Amazon Web Services account. For a FEDERATED catalog, this API operation creates the
        following resources. CFN Stack Name with a maximum length of 128 characters and prefix
        athenafederatedcatalog-CATALOG_NAME_SANITIZED with length 23 characters. Lambda Function Name with a maximum
        length of 64 characters and prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters. Glue
        Connection Name with a maximum length of 255 characters and a prefix
        athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_data_catalog(x_amz_target, request_options=request_options))

    def delete_data_catalog(
        self, x_amz_target: XAmzTargetDeleteDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_data_catalog(x_amz_target, request_options=request_options))

    def get_data_catalog(
        self, x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_data_catalog(x_amz_target, request_options=request_options))

    def list_data_catalogs(
        self, x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the data catalogs in the current Amazon Web Services account. In the Athena console, data catalogs are
        listed as "data sources" on the Data sources page under the Data source name column.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_data_catalogs(x_amz_target, request_options=request_options))

    def update_data_catalog(
        self, x_amz_target: XAmzTargetUpdateDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the data catalog that has the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_data_catalog(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataCatalogsWithRawResponse:
        return self._with_raw_response


class AsyncDataCatalogs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataCatalogsWithRawResponse(client, server, auth)

    async def create_data_catalog(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to
        all users of the same Amazon Web Services account. For a FEDERATED catalog, this API operation creates the
        following resources. CFN Stack Name with a maximum length of 128 characters and prefix
        athenafederatedcatalog-CATALOG_NAME_SANITIZED with length 23 characters. Lambda Function Name with a maximum
        length of 64 characters and prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters. Glue
        Connection Name with a maximum length of 255 characters and a prefix
        athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_data_catalog(x_amz_target, request_options=request_options))

    async def delete_data_catalog(
        self,
        x_amz_target: XAmzTargetDeleteDataCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_data_catalog(x_amz_target, request_options=request_options))

    async def get_data_catalog(
        self, x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_data_catalog(x_amz_target, request_options=request_options))

    async def list_data_catalogs(
        self, x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the data catalogs in the current Amazon Web Services account. In the Athena console, data catalogs are
        listed as "data sources" on the Data sources page under the Data source name column.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_data_catalogs(x_amz_target, request_options=request_options))

    async def update_data_catalog(
        self,
        x_amz_target: XAmzTargetUpdateDataCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the data catalog that has the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_data_catalog(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDataCatalogsWithRawResponse:
        return self._with_raw_response


class DataCatalogsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_catalog(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataCatalogErrorBody]:
        """Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to
        all users of the same Amazon Web Services account. For a FEDERATED catalog, this API operation creates the
        following resources. CFN Stack Name with a maximum length of 128 characters and prefix
        athenafederatedcatalog-CATALOG_NAME_SANITIZED with length 23 characters. Lambda Function Name with a maximum
        length of 64 characters and prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters. Glue
        Connection Name with a maximum length of 255 characters and a prefix
        athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataCatalog"),
            headers=[
                param[XAmzTargetAmazonAthenaDataCatalogsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_data_catalog_error_mapper,
            request_options=request_options,
        )

    def delete_data_catalog(
        self, x_amz_target: XAmzTargetDeleteDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDataCatalogErrorBody]:
        """Deletes a data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataCatalog"),
            headers=[
                param[XAmzTargetDeleteDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_data_catalog_error_mapper,
            request_options=request_options,
        )

    def get_data_catalog(
        self, x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDataCatalogErrorBody]:
        """Returns the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDataCatalog"),
            headers=[
                param[XAmzTargetGetDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_data_catalog_error_mapper,
            request_options=request_options,
        )

    def list_data_catalogs(
        self, x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDataCatalogsErrorBody]:
        """Lists the data catalogs in the current Amazon Web Services account. In the Athena console, data catalogs are
        listed as "data sources" on the Data sources page under the Data source name column.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataCatalogs"),
            headers=[
                param[XAmzTargetListDataCatalogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_data_catalogs_error_mapper,
            request_options=request_options,
        )

    def update_data_catalog(
        self, x_amz_target: XAmzTargetUpdateDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDataCatalogErrorBody]:
        """Updates the data catalog that has the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDataCatalog"),
            headers=[
                param[XAmzTargetUpdateDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_data_catalog_error_mapper,
            request_options=request_options,
        )


class AsyncDataCatalogsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_catalog(
        self,
        x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataCatalogErrorBody]:
        """Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to
        all users of the same Amazon Web Services account. For a FEDERATED catalog, this API operation creates the
        following resources. CFN Stack Name with a maximum length of 128 characters and prefix
        athenafederatedcatalog-CATALOG_NAME_SANITIZED with length 23 characters. Lambda Function Name with a maximum
        length of 64 characters and prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters. Glue
        Connection Name with a maximum length of 255 characters and a prefix
        athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataCatalog"),
            headers=[
                param[XAmzTargetAmazonAthenaDataCatalogsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_data_catalog_error_mapper,
            request_options=request_options,
        )

    async def delete_data_catalog(
        self,
        x_amz_target: XAmzTargetDeleteDataCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDataCatalogErrorBody]:
        """Deletes a data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataCatalog"),
            headers=[
                param[XAmzTargetDeleteDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_data_catalog_error_mapper,
            request_options=request_options,
        )

    async def get_data_catalog(
        self, x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDataCatalogErrorBody]:
        """Returns the specified data catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDataCatalog"),
            headers=[
                param[XAmzTargetGetDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_data_catalog_error_mapper,
            request_options=request_options,
        )

    async def list_data_catalogs(
        self, x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDataCatalogsErrorBody]:
        """Lists the data catalogs in the current Amazon Web Services account. In the Athena console, data catalogs are
        listed as "data sources" on the Data sources page under the Data source name column.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataCatalogs"),
            headers=[
                param[XAmzTargetListDataCatalogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_data_catalogs_error_mapper,
            request_options=request_options,
        )

    async def update_data_catalog(
        self,
        x_amz_target: XAmzTargetUpdateDataCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDataCatalogErrorBody]:
        """Updates the data catalog that has the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDataCatalog"),
            headers=[
                param[XAmzTargetUpdateDataCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_data_catalog_error_mapper,
            request_options=request_options,
        )
