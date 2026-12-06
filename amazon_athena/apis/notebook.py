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
from ..errors.create_notebook_error import CreateNotebookErrorBody, create_notebook_error_mapper
from ..errors.delete_notebook_error import DeleteNotebookErrorBody, delete_notebook_error_mapper
from ..errors.export_notebook_error import ExportNotebookErrorBody, export_notebook_error_mapper
from ..errors.import_notebook_error import ImportNotebookErrorBody, import_notebook_error_mapper
from ..errors.update_notebook_error import UpdateNotebookErrorBody, update_notebook_error_mapper
from ..models.enums.x_amz_target_amazon_athena_notebook_api import XAmzTargetAmazonAthenaNotebookApiOrStr
from ..models.enums.x_amz_target_delete_notebook import XAmzTargetDeleteNotebookOrStr
from ..models.enums.x_amz_target_export_notebook import XAmzTargetExportNotebookOrStr
from ..models.enums.x_amz_target_import_notebook import XAmzTargetImportNotebookOrStr
from ..models.enums.x_amz_target_update_notebook import XAmzTargetUpdateNotebookOrStr
from ..server.server import Server


class Notebook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotebookWithRawResponse(client, server, auth)

    def create_notebook(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an empty ipynb file in the specified Apache Spark enabled workgroup. Throws an error if a file in the
        workgroup with the same name already exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_notebook(x_amz_target, request_options=request_options))

    def delete_notebook(
        self, x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_notebook(x_amz_target, request_options=request_options))

    def export_notebook(
        self, x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Exports the specified notebook and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.export_notebook(x_amz_target, request_options=request_options))

    def import_notebook(
        self, x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Imports a single ipynb file to a Spark enabled workgroup. To import the notebook, the request must specify a
        value for either Payload or NoteBookS3LocationUri. If neither is specified or both are specified, an
        InvalidRequestException occurs. The maximum file size that can be imported is 10 megabytes. If an ipynb file
        with the same name already exists in the workgroup, throws an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.import_notebook(x_amz_target, request_options=request_options))

    def update_notebook(
        self, x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the contents of a Spark notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_notebook(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NotebookWithRawResponse:
        return self._with_raw_response


class AsyncNotebook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotebookWithRawResponse(client, server, auth)

    async def create_notebook(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an empty ipynb file in the specified Apache Spark enabled workgroup. Throws an error if a file in the
        workgroup with the same name already exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_notebook(x_amz_target, request_options=request_options))

    async def delete_notebook(
        self, x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_notebook(x_amz_target, request_options=request_options))

    async def export_notebook(
        self, x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Exports the specified notebook and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.export_notebook(x_amz_target, request_options=request_options))

    async def import_notebook(
        self, x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Imports a single ipynb file to a Spark enabled workgroup. To import the notebook, the request must specify a
        value for either Payload or NoteBookS3LocationUri. If neither is specified or both are specified, an
        InvalidRequestException occurs. The maximum file size that can be imported is 10 megabytes. If an ipynb file
        with the same name already exists in the workgroup, throws an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.import_notebook(x_amz_target, request_options=request_options))

    async def update_notebook(
        self, x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the contents of a Spark notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_notebook(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNotebookWithRawResponse:
        return self._with_raw_response


class NotebookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_notebook(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateNotebookErrorBody]:
        """Creates an empty ipynb file in the specified Apache Spark enabled workgroup. Throws an error if a file in the
        workgroup with the same name already exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateNotebook"),
            headers=[
                param[XAmzTargetAmazonAthenaNotebookApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_notebook_error_mapper,
            request_options=request_options,
        )

    def delete_notebook(
        self, x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteNotebookErrorBody]:
        """Deletes the specified notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNotebook"),
            headers=[
                param[XAmzTargetDeleteNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_notebook_error_mapper,
            request_options=request_options,
        )

    def export_notebook(
        self, x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExportNotebookErrorBody]:
        """Exports the specified notebook and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportNotebook"),
            headers=[
                param[XAmzTargetExportNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_notebook_error_mapper,
            request_options=request_options,
        )

    def import_notebook(
        self, x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportNotebookErrorBody]:
        """Imports a single ipynb file to a Spark enabled workgroup. To import the notebook, the request must specify a
        value for either Payload or NoteBookS3LocationUri. If neither is specified or both are specified, an
        InvalidRequestException occurs. The maximum file size that can be imported is 10 megabytes. If an ipynb file
        with the same name already exists in the workgroup, throws an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportNotebook"),
            headers=[
                param[XAmzTargetImportNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_notebook_error_mapper,
            request_options=request_options,
        )

    def update_notebook(
        self, x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateNotebookErrorBody]:
        """Updates the contents of a Spark notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNotebook"),
            headers=[
                param[XAmzTargetUpdateNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_notebook_error_mapper,
            request_options=request_options,
        )


class AsyncNotebookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_notebook(
        self,
        x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateNotebookErrorBody]:
        """Creates an empty ipynb file in the specified Apache Spark enabled workgroup. Throws an error if a file in the
        workgroup with the same name already exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateNotebook"),
            headers=[
                param[XAmzTargetAmazonAthenaNotebookApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_notebook_error_mapper,
            request_options=request_options,
        )

    async def delete_notebook(
        self, x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteNotebookErrorBody]:
        """Deletes the specified notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNotebook"),
            headers=[
                param[XAmzTargetDeleteNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_notebook_error_mapper,
            request_options=request_options,
        )

    async def export_notebook(
        self, x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExportNotebookErrorBody]:
        """Exports the specified notebook and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportNotebook"),
            headers=[
                param[XAmzTargetExportNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_notebook_error_mapper,
            request_options=request_options,
        )

    async def import_notebook(
        self, x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportNotebookErrorBody]:
        """Imports a single ipynb file to a Spark enabled workgroup. To import the notebook, the request must specify a
        value for either Payload or NoteBookS3LocationUri. If neither is specified or both are specified, an
        InvalidRequestException occurs. The maximum file size that can be imported is 10 megabytes. If an ipynb file
        with the same name already exists in the workgroup, throws an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportNotebook"),
            headers=[
                param[XAmzTargetImportNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_notebook_error_mapper,
            request_options=request_options,
        )

    async def update_notebook(
        self, x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateNotebookErrorBody]:
        """Updates the contents of a Spark notebook.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNotebook"),
            headers=[
                param[XAmzTargetUpdateNotebookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_notebook_error_mapper,
            request_options=request_options,
        )
