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
from ..errors.create_presigned_notebook_url_error import (
    CreatePresignedNotebookUrlErrorBody,
    create_presigned_notebook_url_error_mapper,
)
from ..errors.get_calculation_execution_code_error import (
    GetCalculationExecutionCodeErrorBody,
    get_calculation_execution_code_error_mapper,
)
from ..errors.get_calculation_execution_status_error import (
    GetCalculationExecutionStatusErrorBody,
    get_calculation_execution_status_error_mapper,
)
from ..errors.get_capacity_assignment_configuration_error import (
    GetCapacityAssignmentConfigurationErrorBody,
    get_capacity_assignment_configuration_error_mapper,
)
from ..errors.get_query_results_error import GetQueryResultsErrorBody, get_query_results_error_mapper
from ..errors.get_query_runtime_statistics_error import (
    GetQueryRuntimeStatisticsErrorBody,
    get_query_runtime_statistics_error_mapper,
)
from ..errors.get_resource_dashboard_error import GetResourceDashboardErrorBody, get_resource_dashboard_error_mapper
from ..errors.get_session_endpoint_error import GetSessionEndpointErrorBody, get_session_endpoint_error_mapper
from ..errors.get_session_status_error import GetSessionStatusErrorBody, get_session_status_error_mapper
from ..errors.list_application_dpu_sizes_error import (
    ListApplicationDpuSizesErrorBody,
    list_application_dpu_sizes_error_mapper,
)
from ..errors.list_engine_versions_error import ListEngineVersionsErrorBody, list_engine_versions_error_mapper
from ..errors.list_executors_error import ListExecutorsErrorBody, list_executors_error_mapper
from ..errors.list_notebook_sessions_error import ListNotebookSessionsErrorBody, list_notebook_sessions_error_mapper
from ..errors.list_system_table_statuses_error import (
    ListSystemTableStatusesErrorBody,
    list_system_table_statuses_error_mapper,
)
from ..errors.put_capacity_assignment_configuration_error import (
    PutCapacityAssignmentConfigurationErrorBody,
    put_capacity_assignment_configuration_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.terminate_session_error import TerminateSessionErrorBody, terminate_session_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_amazon_athena_operations_api import XAmzTargetAmazonAthenaOperationsApiOrStr
from ..models.enums.x_amz_target_create_presigned_notebook_url import XAmzTargetCreatePresignedNotebookUrlOrStr
from ..models.enums.x_amz_target_get_calculation_execution_code import XAmzTargetGetCalculationExecutionCodeOrStr
from ..models.enums.x_amz_target_get_calculation_execution_status import XAmzTargetGetCalculationExecutionStatusOrStr
from ..models.enums.x_amz_target_get_capacity_assignment_configuration import (
    XAmzTargetGetCapacityAssignmentConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_query_results import XAmzTargetGetQueryResultsOrStr
from ..models.enums.x_amz_target_get_query_runtime_statistics import XAmzTargetGetQueryRuntimeStatisticsOrStr
from ..models.enums.x_amz_target_get_resource_dashboard import XAmzTargetGetResourceDashboardOrStr
from ..models.enums.x_amz_target_get_session_endpoint import XAmzTargetGetSessionEndpointOrStr
from ..models.enums.x_amz_target_get_session_status import XAmzTargetGetSessionStatusOrStr
from ..models.enums.x_amz_target_list_application_dpu_sizes import XAmzTargetListApplicationDpuSizesOrStr
from ..models.enums.x_amz_target_list_engine_versions import XAmzTargetListEngineVersionsOrStr
from ..models.enums.x_amz_target_list_executors import XAmzTargetListExecutorsOrStr
from ..models.enums.x_amz_target_list_notebook_sessions import XAmzTargetListNotebookSessionsOrStr
from ..models.enums.x_amz_target_list_system_table_statuses import XAmzTargetListSystemTableStatusesOrStr
from ..models.enums.x_amz_target_put_capacity_assignment_configuration import (
    XAmzTargetPutCapacityAssignmentConfigurationOrStr,
)
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_presigned_notebook_url(
        self,
        x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access,
        CreatePresignedNotebookUrl must be called every 10 minutes to refresh the authentication token. For information
        about granting programmatic access, see Grant programmatic access.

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
            self._with_raw_response.create_presigned_notebook_url(x_amz_target, request_options=request_options)
        )

    def get_calculation_execution_code(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the unencrypted code that was executed for the calculation.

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
            self._with_raw_response.get_calculation_execution_code(x_amz_target, request_options=request_options)
        )

    def get_calculation_execution_status(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the status of a current calculation.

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
            self._with_raw_response.get_calculation_execution_status(x_amz_target, request_options=request_options)
        )

    def get_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the capacity assignment configuration for a capacity reservation, if one exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_capacity_assignment_configuration(x_amz_target, request_options=request_options)
        )

    def get_query_results(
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
        return unwrap(self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    def get_query_runtime_statistics(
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
            self._with_raw_response.get_query_runtime_statistics(x_amz_target, request_options=request_options)
        )

    def get_resource_dashboard(
        self, x_amz_target: XAmzTargetGetResourceDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the Live UI/Persistence UI for a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_dashboard(x_amz_target, request_options=request_options))

    def get_session_endpoint(
        self, x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a connection endpoint and authentication token for a given session Id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_session_endpoint(x_amz_target, request_options=request_options))

    def get_session_status(
        self, x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the current status of a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_session_status(x_amz_target, request_options=request_options))

    def list_application_dpu_sizes(
        self,
        x_amz_target: XAmzTargetListApplicationDpuSizesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the supported DPU sizes for the supported application runtimes (for example, Athena notebook version
        1).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_application_dpu_sizes(x_amz_target, request_options=request_options))

    def list_engine_versions(
        self, x_amz_target: XAmzTargetListEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of engine versions that are available to choose from, including the Auto option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_engine_versions(x_amz_target, request_options=request_options))

    def list_executors(
        self, x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists, in descending order, the executors that joined a session. Newer executors are listed first; older
        executors are listed later. The result can be optionally filtered by state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_executors(x_amz_target, request_options=request_options))

    def list_notebook_sessions(
        self, x_amz_target: XAmzTargetListNotebookSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists, in descending order, the sessions that have been created in a notebook that are in an active state
        like CREATING, CREATED, IDLE or BUSY. Newer sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_notebook_sessions(x_amz_target, request_options=request_options))

    def list_system_table_statuses(
        self,
        x_amz_target: XAmzTargetListSystemTableStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the system tables that the account-level configuration activates, along with whether each is currently
        enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_system_table_statuses(x_amz_target, request_options=request_options))

    def put_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Puts a new capacity assignment configuration for a specified capacity reservation. If a capacity assignment
        configuration already exists for the capacity reservation, replaces the existing capacity assignment
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_capacity_assignment_configuration(x_amz_target, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag
        consists of a key and an optional value, both of which you define. For example, you can use tags to categorize
        Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent
        set of tag keys to make it easier to search and filter the resources in your account. For best practices, see
        Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to
        256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following
        characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If
        you specify more than one tag, separate them by commas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def terminate_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates an active session. A TerminateSession call on a session that is already inactive (for example, in
        a FAILED, TERMINATED or TERMINATING state) succeeds but has no effect. Calculations running in the session when
        TerminateSession is called are forcefully stopped, but may display as FAILED instead of STOPPED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.terminate_session(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from an Athena resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_presigned_notebook_url(
        self,
        x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access,
        CreatePresignedNotebookUrl must be called every 10 minutes to refresh the authentication token. For information
        about granting programmatic access, see Grant programmatic access.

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
            await self._with_raw_response.create_presigned_notebook_url(x_amz_target, request_options=request_options)
        )

    async def get_calculation_execution_code(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the unencrypted code that was executed for the calculation.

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
            await self._with_raw_response.get_calculation_execution_code(x_amz_target, request_options=request_options)
        )

    async def get_calculation_execution_status(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the status of a current calculation.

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
            await self._with_raw_response.get_calculation_execution_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the capacity assignment configuration for a capacity reservation, if one exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_capacity_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_query_results(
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
        return unwrap(await self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    async def get_query_runtime_statistics(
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
            await self._with_raw_response.get_query_runtime_statistics(x_amz_target, request_options=request_options)
        )

    async def get_resource_dashboard(
        self,
        x_amz_target: XAmzTargetGetResourceDashboardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the Live UI/Persistence UI for a session.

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
            await self._with_raw_response.get_resource_dashboard(x_amz_target, request_options=request_options)
        )

    async def get_session_endpoint(
        self,
        x_amz_target: XAmzTargetGetSessionEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a connection endpoint and authentication token for a given session Id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_session_endpoint(x_amz_target, request_options=request_options))

    async def get_session_status(
        self, x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the current status of a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_session_status(x_amz_target, request_options=request_options))

    async def list_application_dpu_sizes(
        self,
        x_amz_target: XAmzTargetListApplicationDpuSizesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the supported DPU sizes for the supported application runtimes (for example, Athena notebook version
        1).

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
            await self._with_raw_response.list_application_dpu_sizes(x_amz_target, request_options=request_options)
        )

    async def list_engine_versions(
        self,
        x_amz_target: XAmzTargetListEngineVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of engine versions that are available to choose from, including the Auto option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_engine_versions(x_amz_target, request_options=request_options))

    async def list_executors(
        self, x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists, in descending order, the executors that joined a session. Newer executors are listed first; older
        executors are listed later. The result can be optionally filtered by state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_executors(x_amz_target, request_options=request_options))

    async def list_notebook_sessions(
        self,
        x_amz_target: XAmzTargetListNotebookSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists, in descending order, the sessions that have been created in a notebook that are in an active state
        like CREATING, CREATED, IDLE or BUSY. Newer sessions are listed first; older sessions are listed later.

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
            await self._with_raw_response.list_notebook_sessions(x_amz_target, request_options=request_options)
        )

    async def list_system_table_statuses(
        self,
        x_amz_target: XAmzTargetListSystemTableStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the system tables that the account-level configuration activates, along with whether each is currently
        enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide
        state.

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
            await self._with_raw_response.list_system_table_statuses(x_amz_target, request_options=request_options)
        )

    async def put_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Puts a new capacity assignment configuration for a specified capacity reservation. If a capacity assignment
        configuration already exists for the capacity reservation, replaces the existing capacity assignment
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_capacity_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag
        consists of a key and an optional value, both of which you define. For example, you can use tags to categorize
        Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent
        set of tag keys to make it easier to search and filter the resources in your account. For best practices, see
        Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to
        256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following
        characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If
        you specify more than one tag, separate them by commas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def terminate_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates an active session. A TerminateSession call on a session that is already inactive (for example, in
        a FAILED, TERMINATED or TERMINATING state) succeeds but has no effect. Calculations running in the session when
        TerminateSession is called are forcefully stopped, but may display as FAILED instead of STOPPED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.terminate_session(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from an Athena resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_presigned_notebook_url(
        self,
        x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePresignedNotebookUrlErrorBody]:
        """Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access,
        CreatePresignedNotebookUrl must be called every 10 minutes to refresh the authentication token. For information
        about granting programmatic access, see Grant programmatic access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePresignedNotebookUrl"),
            headers=[
                param[XAmzTargetCreatePresignedNotebookUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_presigned_notebook_url_error_mapper,
            request_options=request_options,
        )

    def get_calculation_execution_code(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCalculationExecutionCodeErrorBody]:
        """Retrieves the unencrypted code that was executed for the calculation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecutionCode"),
            headers=[
                param[XAmzTargetGetCalculationExecutionCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_calculation_execution_code_error_mapper,
            request_options=request_options,
        )

    def get_calculation_execution_status(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCalculationExecutionStatusErrorBody]:
        """Gets the status of a current calculation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecutionStatus"),
            headers=[
                param[XAmzTargetGetCalculationExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_calculation_execution_status_error_mapper,
            request_options=request_options,
        )

    def get_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCapacityAssignmentConfigurationErrorBody]:
        """Gets the capacity assignment configuration for a capacity reservation, if one exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapacityAssignmentConfiguration"),
            headers=[
                param[XAmzTargetGetCapacityAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_capacity_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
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
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    def get_query_runtime_statistics(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueryRuntimeStatisticsErrorBody]:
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
            error_mapper=get_query_runtime_statistics_error_mapper,
            request_options=request_options,
        )

    def get_resource_dashboard(
        self, x_amz_target: XAmzTargetGetResourceDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourceDashboardErrorBody]:
        """Gets the Live UI/Persistence UI for a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceDashboard"),
            headers=[
                param[XAmzTargetGetResourceDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_dashboard_error_mapper,
            request_options=request_options,
        )

    def get_session_endpoint(
        self, x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSessionEndpointErrorBody]:
        """Gets a connection endpoint and authentication token for a given session Id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSessionEndpoint"),
            headers=[
                param[XAmzTargetGetSessionEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_session_status(
        self, x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSessionStatusErrorBody]:
        """Gets the current status of a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSessionStatus"),
            headers=[
                param[XAmzTargetGetSessionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_status_error_mapper,
            request_options=request_options,
        )

    def list_application_dpu_sizes(
        self,
        x_amz_target: XAmzTargetListApplicationDpuSizesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationDpuSizesErrorBody]:
        """Returns the supported DPU sizes for the supported application runtimes (for example, Athena notebook version
        1).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationDPUSizes"),
            headers=[
                param[XAmzTargetListApplicationDpuSizesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_dpu_sizes_error_mapper,
            request_options=request_options,
        )

    def list_engine_versions(
        self, x_amz_target: XAmzTargetListEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEngineVersionsErrorBody]:
        """Returns a list of engine versions that are available to choose from, including the Auto option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEngineVersions"),
            headers=[
                param[XAmzTargetListEngineVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_engine_versions_error_mapper,
            request_options=request_options,
        )

    def list_executors(
        self, x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExecutorsErrorBody]:
        """Lists, in descending order, the executors that joined a session. Newer executors are listed first; older
        executors are listed later. The result can be optionally filtered by state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExecutors"),
            headers=[
                param[XAmzTargetListExecutorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_executors_error_mapper,
            request_options=request_options,
        )

    def list_notebook_sessions(
        self, x_amz_target: XAmzTargetListNotebookSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNotebookSessionsErrorBody]:
        """Lists, in descending order, the sessions that have been created in a notebook that are in an active state
        like CREATING, CREATED, IDLE or BUSY. Newer sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNotebookSessions"),
            headers=[
                param[XAmzTargetListNotebookSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_notebook_sessions_error_mapper,
            request_options=request_options,
        )

    def list_system_table_statuses(
        self,
        x_amz_target: XAmzTargetListSystemTableStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSystemTableStatusesErrorBody]:
        """Lists the system tables that the account-level configuration activates, along with whether each is currently
        enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSystemTableStatuses"),
            headers=[
                param[XAmzTargetListSystemTableStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_system_table_statuses_error_mapper,
            request_options=request_options,
        )

    def put_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCapacityAssignmentConfigurationErrorBody]:
        """Puts a new capacity assignment configuration for a specified capacity reservation. If a capacity assignment
        configuration already exists for the capacity reservation, replaces the existing capacity assignment
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutCapacityAssignmentConfiguration"),
            headers=[
                param[XAmzTargetPutCapacityAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_capacity_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag
        consists of a key and an optional value, both of which you define. For example, you can use tags to categorize
        Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent
        set of tag keys to make it easier to search and filter the resources in your account. For best practices, see
        Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to
        256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following
        characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If
        you specify more than one tag, separate them by commas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def terminate_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateSessionErrorBody]:
        """Terminates an active session. A TerminateSession call on a session that is already inactive (for example, in
        a FAILED, TERMINATED or TERMINATING state) succeeds but has no effect. Calculations running in the session when
        TerminateSession is called are forcefully stopped, but may display as FAILED instead of STOPPED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TerminateSession"),
            headers=[
                param[XAmzTargetAmazonAthenaOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=terminate_session_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from an Athena resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_presigned_notebook_url(
        self,
        x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePresignedNotebookUrlErrorBody]:
        """Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access,
        CreatePresignedNotebookUrl must be called every 10 minutes to refresh the authentication token. For information
        about granting programmatic access, see Grant programmatic access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePresignedNotebookUrl"),
            headers=[
                param[XAmzTargetCreatePresignedNotebookUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_presigned_notebook_url_error_mapper,
            request_options=request_options,
        )

    async def get_calculation_execution_code(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCalculationExecutionCodeErrorBody]:
        """Retrieves the unencrypted code that was executed for the calculation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecutionCode"),
            headers=[
                param[XAmzTargetGetCalculationExecutionCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_calculation_execution_code_error_mapper,
            request_options=request_options,
        )

    async def get_calculation_execution_status(
        self,
        x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCalculationExecutionStatusErrorBody]:
        """Gets the status of a current calculation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCalculationExecutionStatus"),
            headers=[
                param[XAmzTargetGetCalculationExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_calculation_execution_status_error_mapper,
            request_options=request_options,
        )

    async def get_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCapacityAssignmentConfigurationErrorBody]:
        """Gets the capacity assignment configuration for a capacity reservation, if one exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapacityAssignmentConfiguration"),
            headers=[
                param[XAmzTargetGetCapacityAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_capacity_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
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
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    async def get_query_runtime_statistics(
        self,
        x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueryRuntimeStatisticsErrorBody]:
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
            error_mapper=get_query_runtime_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_resource_dashboard(
        self,
        x_amz_target: XAmzTargetGetResourceDashboardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceDashboardErrorBody]:
        """Gets the Live UI/Persistence UI for a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceDashboard"),
            headers=[
                param[XAmzTargetGetResourceDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_dashboard_error_mapper,
            request_options=request_options,
        )

    async def get_session_endpoint(
        self,
        x_amz_target: XAmzTargetGetSessionEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionEndpointErrorBody]:
        """Gets a connection endpoint and authentication token for a given session Id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSessionEndpoint"),
            headers=[
                param[XAmzTargetGetSessionEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_session_status(
        self, x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSessionStatusErrorBody]:
        """Gets the current status of a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSessionStatus"),
            headers=[
                param[XAmzTargetGetSessionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_status_error_mapper,
            request_options=request_options,
        )

    async def list_application_dpu_sizes(
        self,
        x_amz_target: XAmzTargetListApplicationDpuSizesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationDpuSizesErrorBody]:
        """Returns the supported DPU sizes for the supported application runtimes (for example, Athena notebook version
        1).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationDPUSizes"),
            headers=[
                param[XAmzTargetListApplicationDpuSizesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_dpu_sizes_error_mapper,
            request_options=request_options,
        )

    async def list_engine_versions(
        self,
        x_amz_target: XAmzTargetListEngineVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEngineVersionsErrorBody]:
        """Returns a list of engine versions that are available to choose from, including the Auto option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEngineVersions"),
            headers=[
                param[XAmzTargetListEngineVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_engine_versions_error_mapper,
            request_options=request_options,
        )

    async def list_executors(
        self, x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExecutorsErrorBody]:
        """Lists, in descending order, the executors that joined a session. Newer executors are listed first; older
        executors are listed later. The result can be optionally filtered by state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExecutors"),
            headers=[
                param[XAmzTargetListExecutorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_executors_error_mapper,
            request_options=request_options,
        )

    async def list_notebook_sessions(
        self,
        x_amz_target: XAmzTargetListNotebookSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListNotebookSessionsErrorBody]:
        """Lists, in descending order, the sessions that have been created in a notebook that are in an active state
        like CREATING, CREATED, IDLE or BUSY. Newer sessions are listed first; older sessions are listed later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNotebookSessions"),
            headers=[
                param[XAmzTargetListNotebookSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_notebook_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_system_table_statuses(
        self,
        x_amz_target: XAmzTargetListSystemTableStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSystemTableStatusesErrorBody]:
        """Lists the system tables that the account-level configuration activates, along with whether each is currently
        enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSystemTableStatuses"),
            headers=[
                param[XAmzTargetListSystemTableStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_system_table_statuses_error_mapper,
            request_options=request_options,
        )

    async def put_capacity_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCapacityAssignmentConfigurationErrorBody]:
        """Puts a new capacity assignment configuration for a specified capacity reservation. If a capacity assignment
        configuration already exists for the capacity reservation, replaces the existing capacity assignment
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutCapacityAssignmentConfiguration"),
            headers=[
                param[XAmzTargetPutCapacityAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_capacity_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag
        consists of a key and an optional value, both of which you define. For example, you can use tags to categorize
        Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent
        set of tag keys to make it easier to search and filter the resources in your account. For best practices, see
        Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to
        256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following
        characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If
        you specify more than one tag, separate them by commas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def terminate_session(
        self,
        x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateSessionErrorBody]:
        """Terminates an active session. A TerminateSession call on a session that is already inactive (for example, in
        a FAILED, TERMINATED or TERMINATING state) succeeds but has no effect. Calculations running in the session when
        TerminateSession is called are forcefully stopped, but may display as FAILED instead of STOPPED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TerminateSession"),
            headers=[
                param[XAmzTargetAmazonAthenaOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=terminate_session_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from an Athena resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
