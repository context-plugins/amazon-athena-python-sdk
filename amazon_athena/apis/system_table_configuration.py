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
from ..errors.create_system_table_configuration_error import (
    CreateSystemTableConfigurationErrorBody,
    create_system_table_configuration_error_mapper,
)
from ..errors.delete_system_table_configuration_error import (
    DeleteSystemTableConfigurationErrorBody,
    delete_system_table_configuration_error_mapper,
)
from ..errors.get_system_table_configuration_error import (
    GetSystemTableConfigurationErrorBody,
    get_system_table_configuration_error_mapper,
)
from ..errors.update_system_table_configuration_error import (
    UpdateSystemTableConfigurationErrorBody,
    update_system_table_configuration_error_mapper,
)
from ..models.enums.x_amz_target_amazon_athena_system_table_configuration_api import (
    XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_delete_system_table_configuration import XAmzTargetDeleteSystemTableConfigurationOrStr
from ..models.enums.x_amz_target_get_system_table_configuration import XAmzTargetGetSystemTableConfigurationOrStr
from ..models.enums.x_amz_target_update_system_table_configuration import XAmzTargetUpdateSystemTableConfigurationOrStr
from ..server.server import Server


class SystemTableConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SystemTableConfigurationWithRawResponse(client, server, auth)

    def create_system_table_configuration(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables system tables for the current account. System tables are enabled or disabled for the entire account:
        creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration
        to update it.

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
            self._with_raw_response.create_system_table_configuration(x_amz_target, request_options=request_options)
        )

    def delete_system_table_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables system tables for the current account by deleting the account-level configuration. If the
        configuration doesn't exist, the operation succeeds without making any changes. The system table and previously
        published data are left intact.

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
            self._with_raw_response.delete_system_table_configuration(x_amz_target, request_options=request_options)
        )

    def get_system_table_configuration(
        self,
        x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the account-level system tables configuration. Fails with a ResourceNotFoundException if system
        tables are not enabled for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_system_table_configuration(x_amz_target, request_options=request_options)
        )

    def update_system_table_configuration(
        self,
        x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the account-level system tables configuration. If no configuration exists, use
        CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_system_table_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SystemTableConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncSystemTableConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSystemTableConfigurationWithRawResponse(client, server, auth)

    async def create_system_table_configuration(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables system tables for the current account. System tables are enabled or disabled for the entire account:
        creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration
        to update it.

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
            await self._with_raw_response.create_system_table_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_system_table_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables system tables for the current account by deleting the account-level configuration. If the
        configuration doesn't exist, the operation succeeds without making any changes. The system table and previously
        published data are left intact.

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
            await self._with_raw_response.delete_system_table_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_system_table_configuration(
        self,
        x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the account-level system tables configuration. Fails with a ResourceNotFoundException if system
        tables are not enabled for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_system_table_configuration(x_amz_target, request_options=request_options)
        )

    async def update_system_table_configuration(
        self,
        x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the account-level system tables configuration. If no configuration exists, use
        CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException;
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_system_table_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSystemTableConfigurationWithRawResponse:
        return self._with_raw_response


class SystemTableConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_system_table_configuration(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSystemTableConfigurationErrorBody]:
        """Enables system tables for the current account. System tables are enabled or disabled for the entire account:
        creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration
        to update it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSystemTableConfiguration"),
            headers=[
                param[XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_system_table_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSystemTableConfigurationErrorBody]:
        """Disables system tables for the current account by deleting the account-level configuration. If the
        configuration doesn't exist, the operation succeeds without making any changes. The system table and previously
        published data are left intact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSystemTableConfiguration"),
            headers=[
                param[XAmzTargetDeleteSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    def get_system_table_configuration(
        self,
        x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSystemTableConfigurationErrorBody]:
        """Returns the account-level system tables configuration. Fails with a ResourceNotFoundException if system
        tables are not enabled for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSystemTableConfiguration"),
            headers=[
                param[XAmzTargetGetSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    def update_system_table_configuration(
        self,
        x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSystemTableConfigurationErrorBody]:
        """Updates the account-level system tables configuration. If no configuration exists, use
        CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSystemTableConfiguration"),
            headers=[
                param[XAmzTargetUpdateSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_system_table_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncSystemTableConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_system_table_configuration(
        self,
        x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSystemTableConfigurationErrorBody]:
        """Enables system tables for the current account. System tables are enabled or disabled for the entire account:
        creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration
        to update it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSystemTableConfiguration"),
            headers=[
                param[XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_system_table_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSystemTableConfigurationErrorBody]:
        """Disables system tables for the current account by deleting the account-level configuration. If the
        configuration doesn't exist, the operation succeeds without making any changes. The system table and previously
        published data are left intact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSystemTableConfiguration"),
            headers=[
                param[XAmzTargetDeleteSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_system_table_configuration(
        self,
        x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSystemTableConfigurationErrorBody]:
        """Returns the account-level system tables configuration. Fails with a ResourceNotFoundException if system
        tables are not enabled for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSystemTableConfiguration"),
            headers=[
                param[XAmzTargetGetSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_system_table_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_system_table_configuration(
        self,
        x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSystemTableConfigurationErrorBody]:
        """Updates the account-level system tables configuration. If no configuration exists, use
        CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSystemTableConfiguration"),
            headers=[
                param[XAmzTargetUpdateSystemTableConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_system_table_configuration_error_mapper,
            request_options=request_options,
        )
