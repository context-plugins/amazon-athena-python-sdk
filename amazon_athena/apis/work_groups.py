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
from ..errors.create_work_group_error import CreateWorkGroupErrorBody, create_work_group_error_mapper
from ..errors.delete_work_group_error import DeleteWorkGroupErrorBody, delete_work_group_error_mapper
from ..errors.get_work_group_error import GetWorkGroupErrorBody, get_work_group_error_mapper
from ..errors.list_work_groups_error import ListWorkGroupsErrorBody, list_work_groups_error_mapper
from ..errors.update_work_group_error import UpdateWorkGroupErrorBody, update_work_group_error_mapper
from ..models.enums.x_amz_target_amazon_athena_work_groups_api import XAmzTargetAmazonAthenaWorkGroupsApiOrStr
from ..models.enums.x_amz_target_delete_work_group import XAmzTargetDeleteWorkGroupOrStr
from ..models.enums.x_amz_target_get_work_group import XAmzTargetGetWorkGroupOrStr
from ..models.enums.x_amz_target_list_work_groups import XAmzTargetListWorkGroupsOrStr
from ..models.enums.x_amz_target_update_work_group import XAmzTargetUpdateWorkGroupOrStr
from ..server.server import Server


class WorkGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkGroupsWithRawResponse(client, server, auth)

    def create_work_group(
        self,
        x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an
        Athena SQL workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_work_group(x_amz_target, request_options=request_options))

    def delete_work_group(
        self, x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_work_group(x_amz_target, request_options=request_options))

    def get_work_group(
        self, x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the workgroup with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_work_group(x_amz_target, request_options=request_options))

    def list_work_groups(
        self, x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists available workgroups for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_work_groups(x_amz_target, request_options=request_options))

    def update_work_group(
        self, x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only
        ConfigurationUpdates can be specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_work_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> WorkGroupsWithRawResponse:
        return self._with_raw_response


class AsyncWorkGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkGroupsWithRawResponse(client, server, auth)

    async def create_work_group(
        self,
        x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an
        Athena SQL workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_work_group(x_amz_target, request_options=request_options))

    async def delete_work_group(
        self, x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_work_group(x_amz_target, request_options=request_options))

    async def get_work_group(
        self, x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the workgroup with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_work_group(x_amz_target, request_options=request_options))

    async def list_work_groups(
        self, x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists available workgroups for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_work_groups(x_amz_target, request_options=request_options))

    async def update_work_group(
        self, x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only
        ConfigurationUpdates can be specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_work_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWorkGroupsWithRawResponse:
        return self._with_raw_response


class WorkGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_work_group(
        self,
        x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWorkGroupErrorBody]:
        """Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an
        Athena SQL workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateWorkGroup"),
            headers=[
                param[XAmzTargetAmazonAthenaWorkGroupsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_work_group_error_mapper,
            request_options=request_options,
        )

    def delete_work_group(
        self, x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWorkGroupErrorBody]:
        """Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteWorkGroup"),
            headers=[
                param[XAmzTargetDeleteWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_work_group_error_mapper,
            request_options=request_options,
        )

    def get_work_group(
        self, x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetWorkGroupErrorBody]:
        """Returns information about the workgroup with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetWorkGroup"),
            headers=[
                param[XAmzTargetGetWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_work_group_error_mapper,
            request_options=request_options,
        )

    def list_work_groups(
        self, x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWorkGroupsErrorBody]:
        """Lists available workgroups for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListWorkGroups"),
            headers=[
                param[XAmzTargetListWorkGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_work_groups_error_mapper,
            request_options=request_options,
        )

    def update_work_group(
        self, x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWorkGroupErrorBody]:
        """Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only
        ConfigurationUpdates can be specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateWorkGroup"),
            headers=[
                param[XAmzTargetUpdateWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_work_group_error_mapper,
            request_options=request_options,
        )


class AsyncWorkGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_work_group(
        self,
        x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWorkGroupErrorBody]:
        """Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an
        Athena SQL workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateWorkGroup"),
            headers=[
                param[XAmzTargetAmazonAthenaWorkGroupsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_work_group_error_mapper,
            request_options=request_options,
        )

    async def delete_work_group(
        self, x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWorkGroupErrorBody]:
        """Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteWorkGroup"),
            headers=[
                param[XAmzTargetDeleteWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_work_group_error_mapper,
            request_options=request_options,
        )

    async def get_work_group(
        self, x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetWorkGroupErrorBody]:
        """Returns information about the workgroup with the specified name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetWorkGroup"),
            headers=[
                param[XAmzTargetGetWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_work_group_error_mapper,
            request_options=request_options,
        )

    async def list_work_groups(
        self, x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWorkGroupsErrorBody]:
        """Lists available workgroups for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListWorkGroups"),
            headers=[
                param[XAmzTargetListWorkGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_work_groups_error_mapper,
            request_options=request_options,
        )

    async def update_work_group(
        self, x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWorkGroupErrorBody]:
        """Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only
        ConfigurationUpdates can be specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateWorkGroup"),
            headers=[
                param[XAmzTargetUpdateWorkGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_work_group_error_mapper,
            request_options=request_options,
        )
