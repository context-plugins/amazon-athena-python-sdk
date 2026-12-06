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
from ..errors.batch_get_named_query_error import BatchGetNamedQueryErrorBody, batch_get_named_query_error_mapper
from ..errors.create_named_query_error import CreateNamedQueryErrorBody, create_named_query_error_mapper
from ..errors.delete_named_query_error import DeleteNamedQueryErrorBody, delete_named_query_error_mapper
from ..errors.get_named_query_error import GetNamedQueryErrorBody, get_named_query_error_mapper
from ..errors.list_named_queries_error import ListNamedQueriesErrorBody, list_named_queries_error_mapper
from ..errors.update_named_query_error import UpdateNamedQueryErrorBody, update_named_query_error_mapper
from ..models.enums.x_amz_target_amazon_athena_named_queries_api import XAmzTargetAmazonAthenaNamedQueriesApiOrStr
from ..models.enums.x_amz_target_create_named_query import XAmzTargetCreateNamedQueryOrStr
from ..models.enums.x_amz_target_delete_named_query import XAmzTargetDeleteNamedQueryOrStr
from ..models.enums.x_amz_target_get_named_query import XAmzTargetGetNamedQueryOrStr
from ..models.enums.x_amz_target_list_named_queries import XAmzTargetListNamedQueriesOrStr
from ..models.enums.x_amz_target_update_named_query import XAmzTargetUpdateNamedQueryOrStr
from ..server.server import Server


class NamedQueries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NamedQueriesWithRawResponse(client, server, auth)

    def batch_get_named_query(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of
        query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use
        ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be
        retrieved for a submitted query ID, information about the query ID submitted is listed under
        UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get
        details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_named_query(x_amz_target, request_options=request_options))

    def create_named_query(
        self, x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a named query in the specified workgroup. Requires that you have access to the workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_named_query(x_amz_target, request_options=request_options))

    def delete_named_query(
        self, x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the named query if you have access to the workgroup in which the query was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_named_query(x_amz_target, request_options=request_options))

    def get_named_query(
        self, x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a single query. Requires that you have access to the workgroup in which the query
        was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_named_query(x_amz_target, request_options=request_options))

    def list_named_queries(
        self, x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you
        have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary
        workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_named_queries(x_amz_target, request_options=request_options))

    def update_named_query(
        self, x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a NamedQuery object. The database or workgroup cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_named_query(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NamedQueriesWithRawResponse:
        return self._with_raw_response


class AsyncNamedQueries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNamedQueriesWithRawResponse(client, server, auth)

    async def batch_get_named_query(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of
        query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use
        ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be
        retrieved for a submitted query ID, information about the query ID submitted is listed under
        UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get
        details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_named_query(x_amz_target, request_options=request_options)
        )

    async def create_named_query(
        self, x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a named query in the specified workgroup. Requires that you have access to the workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_named_query(x_amz_target, request_options=request_options))

    async def delete_named_query(
        self, x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the named query if you have access to the workgroup in which the query was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_named_query(x_amz_target, request_options=request_options))

    async def get_named_query(
        self, x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a single query. Requires that you have access to the workgroup in which the query
        was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_named_query(x_amz_target, request_options=request_options))

    async def list_named_queries(
        self, x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you
        have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary
        workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_named_queries(x_amz_target, request_options=request_options))

    async def update_named_query(
        self, x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a NamedQuery object. The database or workgroup cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_named_query(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNamedQueriesWithRawResponse:
        return self._with_raw_response


class NamedQueriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_named_query(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetNamedQueryErrorBody]:
        """Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of
        query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use
        ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be
        retrieved for a submitted query ID, information about the query ID submitted is listed under
        UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get
        details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetNamedQuery"),
            headers=[
                param[XAmzTargetAmazonAthenaNamedQueriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_named_query_error_mapper,
            request_options=request_options,
        )

    def create_named_query(
        self, x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateNamedQueryErrorBody]:
        """Creates a named query in the specified workgroup. Requires that you have access to the workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateNamedQuery"),
            headers=[
                param[XAmzTargetCreateNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_named_query_error_mapper,
            request_options=request_options,
        )

    def delete_named_query(
        self, x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteNamedQueryErrorBody]:
        """Deletes the named query if you have access to the workgroup in which the query was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNamedQuery"),
            headers=[
                param[XAmzTargetDeleteNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_named_query_error_mapper,
            request_options=request_options,
        )

    def get_named_query(
        self, x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetNamedQueryErrorBody]:
        """Returns information about a single query. Requires that you have access to the workgroup in which the query
        was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNamedQuery"),
            headers=[
                param[XAmzTargetGetNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_named_query_error_mapper,
            request_options=request_options,
        )

    def list_named_queries(
        self, x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNamedQueriesErrorBody]:
        """Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you
        have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary
        workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNamedQueries"),
            headers=[
                param[XAmzTargetListNamedQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_named_queries_error_mapper,
            request_options=request_options,
        )

    def update_named_query(
        self, x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateNamedQueryErrorBody]:
        """Updates a NamedQuery object. The database or workgroup cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNamedQuery"),
            headers=[
                param[XAmzTargetUpdateNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_named_query_error_mapper,
            request_options=request_options,
        )


class AsyncNamedQueriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_named_query(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetNamedQueryErrorBody]:
        """Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of
        query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use
        ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be
        retrieved for a submitted query ID, information about the query ID submitted is listed under
        UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get
        details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetNamedQuery"),
            headers=[
                param[XAmzTargetAmazonAthenaNamedQueriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_named_query_error_mapper,
            request_options=request_options,
        )

    async def create_named_query(
        self, x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateNamedQueryErrorBody]:
        """Creates a named query in the specified workgroup. Requires that you have access to the workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateNamedQuery"),
            headers=[
                param[XAmzTargetCreateNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_named_query_error_mapper,
            request_options=request_options,
        )

    async def delete_named_query(
        self, x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteNamedQueryErrorBody]:
        """Deletes the named query if you have access to the workgroup in which the query was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNamedQuery"),
            headers=[
                param[XAmzTargetDeleteNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_named_query_error_mapper,
            request_options=request_options,
        )

    async def get_named_query(
        self, x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetNamedQueryErrorBody]:
        """Returns information about a single query. Requires that you have access to the workgroup in which the query
        was saved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNamedQuery"),
            headers=[
                param[XAmzTargetGetNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_named_query_error_mapper,
            request_options=request_options,
        )

    async def list_named_queries(
        self, x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNamedQueriesErrorBody]:
        """Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you
        have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary
        workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNamedQueries"),
            headers=[
                param[XAmzTargetListNamedQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_named_queries_error_mapper,
            request_options=request_options,
        )

    async def update_named_query(
        self, x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateNamedQueryErrorBody]:
        """Updates a NamedQuery object. The database or workgroup cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNamedQuery"),
            headers=[
                param[XAmzTargetUpdateNamedQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_named_query_error_mapper,
            request_options=request_options,
        )
