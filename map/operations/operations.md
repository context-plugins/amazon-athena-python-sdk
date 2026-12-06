<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_athena/apis/operations.py` · 18 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_presigned_notebook_url

- **Route**: `POST /#CreatePresignedNotebookUrl`
- **Auth**: `sigv4`
- **Signature**: `def create_presigned_notebook_url(x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePresignedNotebookUrlErrorBody]`
- **Error**: `CreatePresignedNotebookUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePresignedNotebookUrlOrStr` | `amazon_athena/models/enums/x_amz_target_create_presigned_notebook_url.py` |
| `CreatePresignedNotebookUrlErrorBody` | `amazon_athena/errors/create_presigned_notebook_url_error.py` |

### client.operations.get_calculation_execution_code

- **Route**: `POST /#GetCalculationExecutionCode`
- **Auth**: `sigv4`
- **Signature**: `def get_calculation_execution_code(x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCalculationExecutionCodeErrorBody]`
- **Error**: `GetCalculationExecutionCodeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCalculationExecutionCodeOrStr` | `amazon_athena/models/enums/x_amz_target_get_calculation_execution_code.py` |
| `GetCalculationExecutionCodeErrorBody` | `amazon_athena/errors/get_calculation_execution_code_error.py` |

### client.operations.get_calculation_execution_status

- **Route**: `POST /#GetCalculationExecutionStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_calculation_execution_status(x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCalculationExecutionStatusErrorBody]`
- **Error**: `GetCalculationExecutionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCalculationExecutionStatusOrStr` | `amazon_athena/models/enums/x_amz_target_get_calculation_execution_status.py` |
| `GetCalculationExecutionStatusErrorBody` | `amazon_athena/errors/get_calculation_execution_status_error.py` |

### client.operations.get_capacity_assignment_configuration

- **Route**: `POST /#GetCapacityAssignmentConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_capacity_assignment_configuration(x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCapacityAssignmentConfigurationErrorBody]`
- **Error**: `GetCapacityAssignmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCapacityAssignmentConfigurationOrStr` | `amazon_athena/models/enums/x_amz_target_get_capacity_assignment_configuration.py` |
| `GetCapacityAssignmentConfigurationErrorBody` | `amazon_athena/errors/get_capacity_assignment_configuration_error.py` |

### client.operations.get_query_results

- **Route**: `POST /#GetQueryResults`
- **Auth**: `sigv4`
- **Signature**: `def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryResultsErrorBody]`
- **Error**: `GetQueryResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryResultsOrStr` | `amazon_athena/models/enums/x_amz_target_get_query_results.py` |
| `GetQueryResultsErrorBody` | `amazon_athena/errors/get_query_results_error.py` |

### client.operations.get_query_runtime_statistics

- **Route**: `POST /#GetQueryRuntimeStatistics`
- **Auth**: `sigv4`
- **Signature**: `def get_query_runtime_statistics(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryRuntimeStatisticsErrorBody]`
- **Error**: `GetQueryRuntimeStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryRuntimeStatisticsOrStr` | `amazon_athena/models/enums/x_amz_target_get_query_runtime_statistics.py` |
| `GetQueryRuntimeStatisticsErrorBody` | `amazon_athena/errors/get_query_runtime_statistics_error.py` |

### client.operations.get_resource_dashboard

- **Route**: `POST /#GetResourceDashboard`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_dashboard(x_amz_target: XAmzTargetGetResourceDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourceDashboardErrorBody]`
- **Error**: `GetResourceDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourceDashboardOrStr` | `amazon_athena/models/enums/x_amz_target_get_resource_dashboard.py` |
| `GetResourceDashboardErrorBody` | `amazon_athena/errors/get_resource_dashboard_error.py` |

### client.operations.get_session_endpoint

- **Route**: `POST /#GetSessionEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def get_session_endpoint(x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionEndpointErrorBody]`
- **Error**: `GetSessionEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSessionEndpointOrStr` | `amazon_athena/models/enums/x_amz_target_get_session_endpoint.py` |
| `GetSessionEndpointErrorBody` | `amazon_athena/errors/get_session_endpoint_error.py` |

### client.operations.get_session_status

- **Route**: `POST /#GetSessionStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_session_status(x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionStatusErrorBody]`
- **Error**: `GetSessionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSessionStatusOrStr` | `amazon_athena/models/enums/x_amz_target_get_session_status.py` |
| `GetSessionStatusErrorBody` | `amazon_athena/errors/get_session_status_error.py` |

### client.operations.list_application_dpu_sizes

- **Route**: `POST /#ListApplicationDPUSizes`
- **Auth**: `sigv4`
- **Signature**: `def list_application_dpu_sizes(x_amz_target: XAmzTargetListApplicationDpuSizesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationDpuSizesErrorBody]`
- **Error**: `ListApplicationDpuSizesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationDpuSizesOrStr` | `amazon_athena/models/enums/x_amz_target_list_application_dpu_sizes.py` |
| `ListApplicationDpuSizesErrorBody` | `amazon_athena/errors/list_application_dpu_sizes_error.py` |

### client.operations.list_engine_versions

- **Route**: `POST /#ListEngineVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_engine_versions(x_amz_target: XAmzTargetListEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEngineVersionsErrorBody]`
- **Error**: `ListEngineVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEngineVersionsOrStr` | `amazon_athena/models/enums/x_amz_target_list_engine_versions.py` |
| `ListEngineVersionsErrorBody` | `amazon_athena/errors/list_engine_versions_error.py` |

### client.operations.list_executors

- **Route**: `POST /#ListExecutors`
- **Auth**: `sigv4`
- **Signature**: `def list_executors(x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExecutorsErrorBody]`
- **Error**: `ListExecutorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExecutorsOrStr` | `amazon_athena/models/enums/x_amz_target_list_executors.py` |
| `ListExecutorsErrorBody` | `amazon_athena/errors/list_executors_error.py` |

### client.operations.list_notebook_sessions

- **Route**: `POST /#ListNotebookSessions`
- **Auth**: `sigv4`
- **Signature**: `def list_notebook_sessions(x_amz_target: XAmzTargetListNotebookSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNotebookSessionsErrorBody]`
- **Error**: `ListNotebookSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNotebookSessionsOrStr` | `amazon_athena/models/enums/x_amz_target_list_notebook_sessions.py` |
| `ListNotebookSessionsErrorBody` | `amazon_athena/errors/list_notebook_sessions_error.py` |

### client.operations.list_system_table_statuses

- **Route**: `POST /#ListSystemTableStatuses`
- **Auth**: `sigv4`
- **Signature**: `def list_system_table_statuses(x_amz_target: XAmzTargetListSystemTableStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSystemTableStatusesErrorBody]`
- **Error**: `ListSystemTableStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSystemTableStatusesOrStr` | `amazon_athena/models/enums/x_amz_target_list_system_table_statuses.py` |
| `ListSystemTableStatusesErrorBody` | `amazon_athena/errors/list_system_table_statuses_error.py` |

### client.operations.put_capacity_assignment_configuration

- **Route**: `POST /#PutCapacityAssignmentConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def put_capacity_assignment_configuration(x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutCapacityAssignmentConfigurationErrorBody]`
- **Error**: `PutCapacityAssignmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutCapacityAssignmentConfigurationOrStr` | `amazon_athena/models/enums/x_amz_target_put_capacity_assignment_configuration.py` |
| `PutCapacityAssignmentConfigurationErrorBody` | `amazon_athena/errors/put_capacity_assignment_configuration_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_athena/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_athena/errors/tag_resource_error.py` |

### client.operations.terminate_session

- **Route**: `POST /#TerminateSession`
- **Auth**: `sigv4`
- **Signature**: `def terminate_session(x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TerminateSessionErrorBody]`
- **Error**: `TerminateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaOperationsApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_operations_api.py` |
| `TerminateSessionErrorBody` | `amazon_athena/errors/terminate_session_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_athena/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_athena/errors/untag_resource_error.py` |

