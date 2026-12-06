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
from ..errors.batch_get_prepared_statement_error import (
    BatchGetPreparedStatementErrorBody,
    batch_get_prepared_statement_error_mapper,
)
from ..errors.create_prepared_statement_error import (
    CreatePreparedStatementErrorBody,
    create_prepared_statement_error_mapper,
)
from ..errors.delete_prepared_statement_error import (
    DeletePreparedStatementErrorBody,
    delete_prepared_statement_error_mapper,
)
from ..errors.get_prepared_statement_error import GetPreparedStatementErrorBody, get_prepared_statement_error_mapper
from ..errors.list_prepared_statements_error import (
    ListPreparedStatementsErrorBody,
    list_prepared_statements_error_mapper,
)
from ..errors.update_prepared_statement_error import (
    UpdatePreparedStatementErrorBody,
    update_prepared_statement_error_mapper,
)
from ..models.enums.x_amz_target_amazon_athena_prepared_statements_api import (
    XAmzTargetAmazonAthenaPreparedStatementsApiOrStr,
)
from ..models.enums.x_amz_target_create_prepared_statement import XAmzTargetCreatePreparedStatementOrStr
from ..models.enums.x_amz_target_delete_prepared_statement import XAmzTargetDeletePreparedStatementOrStr
from ..models.enums.x_amz_target_get_prepared_statement import XAmzTargetGetPreparedStatementOrStr
from ..models.enums.x_amz_target_list_prepared_statements import XAmzTargetListPreparedStatementsOrStr
from ..models.enums.x_amz_target_update_prepared_statement import XAmzTargetUpdatePreparedStatementOrStr
from ..server.server import Server


class PreparedStatements:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PreparedStatementsWithRawResponse(client, server, auth)

    def batch_get_prepared_statement(
        self,
        x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array
        of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared
        statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed
        in UnprocessedPreparedStatementNames.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_prepared_statement(x_amz_target, request_options=request_options)
        )

    def create_prepared_statement(
        self,
        x_amz_target: XAmzTargetCreatePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a prepared statement for use with SQL queries in Athena.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_prepared_statement(x_amz_target, request_options=request_options))

    def delete_prepared_statement(
        self,
        x_amz_target: XAmzTargetDeletePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_prepared_statement(x_amz_target, request_options=request_options))

    def get_prepared_statement(
        self, x_amz_target: XAmzTargetGetPreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_prepared_statement(x_amz_target, request_options=request_options))

    def list_prepared_statements(
        self,
        x_amz_target: XAmzTargetListPreparedStatementsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the prepared statements in the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_prepared_statements(x_amz_target, request_options=request_options))

    def update_prepared_statement(
        self,
        x_amz_target: XAmzTargetUpdatePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a prepared statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_prepared_statement(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PreparedStatementsWithRawResponse:
        return self._with_raw_response


class AsyncPreparedStatements:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPreparedStatementsWithRawResponse(client, server, auth)

    async def batch_get_prepared_statement(
        self,
        x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array
        of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared
        statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed
        in UnprocessedPreparedStatementNames.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_prepared_statement(x_amz_target, request_options=request_options)
        )

    async def create_prepared_statement(
        self,
        x_amz_target: XAmzTargetCreatePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a prepared statement for use with SQL queries in Athena.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_prepared_statement(x_amz_target, request_options=request_options)
        )

    async def delete_prepared_statement(
        self,
        x_amz_target: XAmzTargetDeletePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the prepared statement with the specified name from the specified workgroup.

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
            await self._with_raw_response.delete_prepared_statement(x_amz_target, request_options=request_options)
        )

    async def get_prepared_statement(
        self,
        x_amz_target: XAmzTargetGetPreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the prepared statement with the specified name from the specified workgroup.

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
            await self._with_raw_response.get_prepared_statement(x_amz_target, request_options=request_options)
        )

    async def list_prepared_statements(
        self,
        x_amz_target: XAmzTargetListPreparedStatementsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the prepared statements in the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_prepared_statements(x_amz_target, request_options=request_options)
        )

    async def update_prepared_statement(
        self,
        x_amz_target: XAmzTargetUpdatePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a prepared statement.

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
            await self._with_raw_response.update_prepared_statement(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPreparedStatementsWithRawResponse:
        return self._with_raw_response


class PreparedStatementsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_prepared_statement(
        self,
        x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetPreparedStatementErrorBody]:
        """Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array
        of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared
        statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed
        in UnprocessedPreparedStatementNames.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetPreparedStatement"),
            headers=[
                param[XAmzTargetAmazonAthenaPreparedStatementsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_prepared_statement_error_mapper,
            request_options=request_options,
        )

    def create_prepared_statement(
        self,
        x_amz_target: XAmzTargetCreatePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePreparedStatementErrorBody]:
        """Creates a prepared statement for use with SQL queries in Athena.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePreparedStatement"),
            headers=[
                param[XAmzTargetCreatePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_prepared_statement_error_mapper,
            request_options=request_options,
        )

    def delete_prepared_statement(
        self,
        x_amz_target: XAmzTargetDeletePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePreparedStatementErrorBody]:
        """Deletes the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePreparedStatement"),
            headers=[
                param[XAmzTargetDeletePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_prepared_statement_error_mapper,
            request_options=request_options,
        )

    def get_prepared_statement(
        self, x_amz_target: XAmzTargetGetPreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPreparedStatementErrorBody]:
        """Retrieves the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPreparedStatement"),
            headers=[
                param[XAmzTargetGetPreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_prepared_statement_error_mapper,
            request_options=request_options,
        )

    def list_prepared_statements(
        self,
        x_amz_target: XAmzTargetListPreparedStatementsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPreparedStatementsErrorBody]:
        """Lists the prepared statements in the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPreparedStatements"),
            headers=[
                param[XAmzTargetListPreparedStatementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_prepared_statements_error_mapper,
            request_options=request_options,
        )

    def update_prepared_statement(
        self,
        x_amz_target: XAmzTargetUpdatePreparedStatementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePreparedStatementErrorBody]:
        """Updates a prepared statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePreparedStatement"),
            headers=[
                param[XAmzTargetUpdatePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_prepared_statement_error_mapper,
            request_options=request_options,
        )


class AsyncPreparedStatementsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_prepared_statement(
        self,
        x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetPreparedStatementErrorBody]:
        """Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array
        of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared
        statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed
        in UnprocessedPreparedStatementNames.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetPreparedStatement"),
            headers=[
                param[XAmzTargetAmazonAthenaPreparedStatementsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_prepared_statement_error_mapper,
            request_options=request_options,
        )

    async def create_prepared_statement(
        self,
        x_amz_target: XAmzTargetCreatePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePreparedStatementErrorBody]:
        """Creates a prepared statement for use with SQL queries in Athena.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePreparedStatement"),
            headers=[
                param[XAmzTargetCreatePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_prepared_statement_error_mapper,
            request_options=request_options,
        )

    async def delete_prepared_statement(
        self,
        x_amz_target: XAmzTargetDeletePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePreparedStatementErrorBody]:
        """Deletes the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePreparedStatement"),
            headers=[
                param[XAmzTargetDeletePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_prepared_statement_error_mapper,
            request_options=request_options,
        )

    async def get_prepared_statement(
        self,
        x_amz_target: XAmzTargetGetPreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPreparedStatementErrorBody]:
        """Retrieves the prepared statement with the specified name from the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPreparedStatement"),
            headers=[
                param[XAmzTargetGetPreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_prepared_statement_error_mapper,
            request_options=request_options,
        )

    async def list_prepared_statements(
        self,
        x_amz_target: XAmzTargetListPreparedStatementsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPreparedStatementsErrorBody]:
        """Lists the prepared statements in the specified workgroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPreparedStatements"),
            headers=[
                param[XAmzTargetListPreparedStatementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_prepared_statements_error_mapper,
            request_options=request_options,
        )

    async def update_prepared_statement(
        self,
        x_amz_target: XAmzTargetUpdatePreparedStatementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePreparedStatementErrorBody]:
        """Updates a prepared statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePreparedStatement"),
            headers=[
                param[XAmzTargetUpdatePreparedStatementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_prepared_statement_error_mapper,
            request_options=request_options,
        )
