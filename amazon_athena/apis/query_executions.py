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
from ..errors.batch_get_query_execution_error import (
    BatchGetQueryExecutionErrorBody,
    batch_get_query_execution_error_mapper,
)
from ..errors.get_query_execution_error import GetQueryExecutionErrorBody, get_query_execution_error_mapper
from ..errors.get_query_results2_error import GetQueryResults2ErrorBody, get_query_results2_error_mapper
from ..errors.get_query_runtime_statistics2_error import (
    GetQueryRuntimeStatistics2ErrorBody,
    get_query_runtime_statistics2_error_mapper,
)
from ..errors.list_query_executions_error import ListQueryExecutionsErrorBody, list_query_executions_error_mapper
from ..errors.start_query_execution_error import StartQueryExecutionErrorBody, start_query_execution_error_mapper
from ..errors.stop_query_execution_error import StopQueryExecutionErrorBody, stop_query_execution_error_mapper
from ..models.enums.x_amz_target_amazon_athena_query_executions_api import XAmzTargetAmazonAthenaQueryExecutionsApiOrStr
from ..models.enums.x_amz_target_get_query_execution import XAmzTargetGetQueryExecutionOrStr
from ..models.enums.x_amz_target_get_query_results import XAmzTargetGetQueryResultsOrStr
from ..models.enums.x_amz_target_get_query_runtime_statistics import XAmzTargetGetQueryRuntimeStatisticsOrStr
from ..models.enums.x_amz_target_list_query_executions import XAmzTargetListQueryExecutionsOrStr
from ..models.enums.x_amz_target_start_query_execution import XAmzTargetStartQueryExecutionOrStr
from ..models.enums.x_amz_target_stop_query_execution import XAmzTargetStopQueryExecutionOrStr
from ..server.server import Server


class QueryExecutions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueryExecutionsWithRawResponse(client, server, auth)

    def batch_get_query_execution(
        self,
        x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single query execution or a list of up to 50 query executions, which you provide as
        an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran.
        To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named
        (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_query_execution(x_amz_target, request_options=request_options))

    def get_query_execution(
        self, x_amz_target: XAmzTargetGetQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a single execution of a query if you have access to the workgroup in which the
        query ran. Each time a query executes, information about the query execution is saved with a unique ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_query_execution(x_amz_target, request_options=request_options))

    def get_query_results2(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Streams the results of a single query execution specified by QueryExecutionId from the Athena query results
        location in Amazon S3. For more information, see Working with query results, recent queries, and output files in
        the Amazon Athena User Guide. This request does not execute the query but returns results. Use
        StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to
        call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results
        location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are
        able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To
        restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_query_results2(x_amz_target, request_options=request_options))

    def get_query_runtime_statistics2(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns query execution runtime statistics related to a single execution of a query if you have access to the
        workgroup in which the query ran. Statistics from the Timeline section of the response object are available as
        soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in
        the response (like stage-level input and output row count and data size) are updated asynchronously and may not
        be available immediately after a query completes or, in some cases, may not be returned. The non-timeline
        statistics are also not included when a query has row-level filters defined in Lake Formation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_query_runtime_statistics2(x_amz_target, request_options=request_options)
        )

    def list_query_executions(
        self, x_amz_target: XAmzTargetListQueryExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a
        query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the
        primary workgroup. Requires you to have access to the workgroup in which the queries ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_query_executions(x_amz_target, request_options=request_options))

    def start_query_execution(
        self, x_amz_target: XAmzTargetStartQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Runs the SQL query statements contained in the Query. Requires you to have access to the workgroup in which
        the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog.
        For code samples using the Amazon Web Services SDK for Java, see Examples and Code Samples in the Amazon Athena
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.start_query_execution(x_amz_target, request_options=request_options))

    def stop_query_execution(
        self, x_amz_target: XAmzTargetStopQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a query execution. Requires you to have access to the workgroup in which the query ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_query_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QueryExecutionsWithRawResponse:
        return self._with_raw_response


class AsyncQueryExecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueryExecutionsWithRawResponse(client, server, auth)

    async def batch_get_query_execution(
        self,
        x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of a single query execution or a list of up to 50 query executions, which you provide as
        an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran.
        To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named
        (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_query_execution(x_amz_target, request_options=request_options)
        )

    async def get_query_execution(
        self,
        x_amz_target: XAmzTargetGetQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a single execution of a query if you have access to the workgroup in which the
        query ran. Each time a query executes, information about the query execution is saved with a unique ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_query_execution(x_amz_target, request_options=request_options))

    async def get_query_results2(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Streams the results of a single query execution specified by QueryExecutionId from the Athena query results
        location in Amazon S3. For more information, see Working with query results, recent queries, and output files in
        the Amazon Athena User Guide. This request does not execute the query but returns results. Use
        StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to
        call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results
        location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are
        able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To
        restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_query_results2(x_amz_target, request_options=request_options))

    async def get_query_runtime_statistics2(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns query execution runtime statistics related to a single execution of a query if you have access to the
        workgroup in which the query ran. Statistics from the Timeline section of the response object are available as
        soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in
        the response (like stage-level input and output row count and data size) are updated asynchronously and may not
        be available immediately after a query completes or, in some cases, may not be returned. The non-timeline
        statistics are also not included when a query has row-level filters defined in Lake Formation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_query_runtime_statistics2(x_amz_target, request_options=request_options)
        )

    async def list_query_executions(
        self,
        x_amz_target: XAmzTargetListQueryExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a
        query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the
        primary workgroup. Requires you to have access to the workgroup in which the queries ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_query_executions(x_amz_target, request_options=request_options)
        )

    async def start_query_execution(
        self,
        x_amz_target: XAmzTargetStartQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs the SQL query statements contained in the Query. Requires you to have access to the workgroup in which
        the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog.
        For code samples using the Amazon Web Services SDK for Java, see Examples and Code Samples in the Amazon Athena
        User Guide.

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
            await self._with_raw_response.start_query_execution(x_amz_target, request_options=request_options)
        )

    async def stop_query_execution(
        self,
        x_amz_target: XAmzTargetStopQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops a query execution. Requires you to have access to the workgroup in which the query ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_query_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncQueryExecutionsWithRawResponse:
        return self._with_raw_response


class QueryExecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_query_execution(
        self,
        x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetQueryExecutionErrorBody]:
        """Returns the details of a single query execution or a list of up to 50 query executions, which you provide as
        an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran.
        To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named
        (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetQueryExecution"),
            headers=[
                param[XAmzTargetAmazonAthenaQueryExecutionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_query_execution_error_mapper,
            request_options=request_options,
        )

    def get_query_execution(
        self, x_amz_target: XAmzTargetGetQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryExecutionErrorBody]:
        """Returns information about a single execution of a query if you have access to the workgroup in which the
        query ran. Each time a query executes, information about the query execution is saved with a unique ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryExecution"),
            headers=[
                param[XAmzTargetGetQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_execution_error_mapper,
            request_options=request_options,
        )

    def get_query_results2(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResults2ErrorBody]:
        """Streams the results of a single query execution specified by QueryExecutionId from the Athena query results
        location in Amazon S3. For more information, see Working with query results, recent queries, and output files in
        the Amazon Athena User Guide. This request does not execute the query but returns results. Use
        StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to
        call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results
        location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are
        able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To
        restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_results2_error_mapper,
            request_options=request_options,
        )

    def get_query_runtime_statistics2(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueryRuntimeStatistics2ErrorBody]:
        """Returns query execution runtime statistics related to a single execution of a query if you have access to the
        workgroup in which the query ran. Statistics from the Timeline section of the response object are available as
        soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in
        the response (like stage-level input and output row count and data size) are updated asynchronously and may not
        be available immediately after a query completes or, in some cases, may not be returned. The non-timeline
        statistics are also not included when a query has row-level filters defined in Lake Formation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryRuntimeStatistics"),
            headers=[
                param[XAmzTargetGetQueryRuntimeStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_runtime_statistics2_error_mapper,
            request_options=request_options,
        )

    def list_query_executions(
        self, x_amz_target: XAmzTargetListQueryExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListQueryExecutionsErrorBody]:
        """Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a
        query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the
        primary workgroup. Requires you to have access to the workgroup in which the queries ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueryExecutions"),
            headers=[
                param[XAmzTargetListQueryExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_query_executions_error_mapper,
            request_options=request_options,
        )

    def start_query_execution(
        self, x_amz_target: XAmzTargetStartQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQueryExecutionErrorBody]:
        """Runs the SQL query statements contained in the Query. Requires you to have access to the workgroup in which
        the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog.
        For code samples using the Amazon Web Services SDK for Java, see Examples and Code Samples in the Amazon Athena
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQueryExecution"),
            headers=[
                param[XAmzTargetStartQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_query_execution_error_mapper,
            request_options=request_options,
        )

    def stop_query_execution(
        self, x_amz_target: XAmzTargetStopQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopQueryExecutionErrorBody]:
        """Stops a query execution. Requires you to have access to the workgroup in which the query ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQueryExecution"),
            headers=[
                param[XAmzTargetStopQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_query_execution_error_mapper,
            request_options=request_options,
        )


class AsyncQueryExecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_query_execution(
        self,
        x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetQueryExecutionErrorBody]:
        """Returns the details of a single query execution or a list of up to 50 query executions, which you provide as
        an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran.
        To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named
        (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetQueryExecution"),
            headers=[
                param[XAmzTargetAmazonAthenaQueryExecutionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_query_execution_error_mapper,
            request_options=request_options,
        )

    async def get_query_execution(
        self,
        x_amz_target: XAmzTargetGetQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueryExecutionErrorBody]:
        """Returns information about a single execution of a query if you have access to the workgroup in which the
        query ran. Each time a query executes, information about the query execution is saved with a unique ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryExecution"),
            headers=[
                param[XAmzTargetGetQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_execution_error_mapper,
            request_options=request_options,
        )

    async def get_query_results2(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResults2ErrorBody]:
        """Streams the results of a single query execution specified by QueryExecutionId from the Athena query results
        location in Amazon S3. For more information, see Working with query results, recent queries, and output files in
        the Amazon Athena User Guide. This request does not execute the query but returns results. Use
        StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to
        call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results
        location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are
        able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To
        restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_results2_error_mapper,
            request_options=request_options,
        )

    async def get_query_runtime_statistics2(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueryRuntimeStatistics2ErrorBody]:
        """Returns query execution runtime statistics related to a single execution of a query if you have access to the
        workgroup in which the query ran. Statistics from the Timeline section of the response object are available as
        soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in
        the response (like stage-level input and output row count and data size) are updated asynchronously and may not
        be available immediately after a query completes or, in some cases, may not be returned. The non-timeline
        statistics are also not included when a query has row-level filters defined in Lake Formation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryRuntimeStatistics"),
            headers=[
                param[XAmzTargetGetQueryRuntimeStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_runtime_statistics2_error_mapper,
            request_options=request_options,
        )

    async def list_query_executions(
        self,
        x_amz_target: XAmzTargetListQueryExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListQueryExecutionsErrorBody]:
        """Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a
        query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the
        primary workgroup. Requires you to have access to the workgroup in which the queries ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueryExecutions"),
            headers=[
                param[XAmzTargetListQueryExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_query_executions_error_mapper,
            request_options=request_options,
        )

    async def start_query_execution(
        self,
        x_amz_target: XAmzTargetStartQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartQueryExecutionErrorBody]:
        """Runs the SQL query statements contained in the Query. Requires you to have access to the workgroup in which
        the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog.
        For code samples using the Amazon Web Services SDK for Java, see Examples and Code Samples in the Amazon Athena
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQueryExecution"),
            headers=[
                param[XAmzTargetStartQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_query_execution_error_mapper,
            request_options=request_options,
        )

    async def stop_query_execution(
        self,
        x_amz_target: XAmzTargetStopQueryExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopQueryExecutionErrorBody]:
        """Stops a query execution. Requires you to have access to the workgroup in which the query ran.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQueryExecution"),
            headers=[
                param[XAmzTargetStopQueryExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_query_execution_error_mapper,
            request_options=request_options,
        )
