<!-- Generated file — do not edit; regenerated with the SDK. -->

# QueryExecutions — operations

Accessor: `client.query_executions` · Source: `amazon_athena/apis/query_executions.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query_executions.batch_get_query_execution

- **Route**: `POST /#BatchGetQueryExecution`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_query_execution(x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetQueryExecutionErrorBody]`
- **Error**: `BatchGetQueryExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaQueryExecutionsApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_query_executions_api.py` |
| `BatchGetQueryExecutionErrorBody` | `amazon_athena/errors/batch_get_query_execution_error.py` |

### client.query_executions.get_query_execution

- **Route**: `POST /#GetQueryExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_query_execution(x_amz_target: XAmzTargetGetQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryExecutionErrorBody]`
- **Error**: `GetQueryExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryExecutionOrStr` | `amazon_athena/models/enums/x_amz_target_get_query_execution.py` |
| `GetQueryExecutionErrorBody` | `amazon_athena/errors/get_query_execution_error.py` |

### client.query_executions.get_query_results2

- **Route**: `POST /#GetQueryResults`
- **Auth**: `sigv4`
- **Signature**: `def get_query_results2(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryResults2ErrorBody]`
- **Error**: `GetQueryResults2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryResultsOrStr` | `amazon_athena/models/enums/x_amz_target_get_query_results.py` |
| `GetQueryResults2ErrorBody` | `amazon_athena/errors/get_query_results2_error.py` |

### client.query_executions.get_query_runtime_statistics2

- **Route**: `POST /#GetQueryRuntimeStatistics`
- **Auth**: `sigv4`
- **Signature**: `def get_query_runtime_statistics2(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryRuntimeStatistics2ErrorBody]`
- **Error**: `GetQueryRuntimeStatistics2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryRuntimeStatisticsOrStr` | `amazon_athena/models/enums/x_amz_target_get_query_runtime_statistics.py` |
| `GetQueryRuntimeStatistics2ErrorBody` | `amazon_athena/errors/get_query_runtime_statistics2_error.py` |

### client.query_executions.list_query_executions

- **Route**: `POST /#ListQueryExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_query_executions(x_amz_target: XAmzTargetListQueryExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListQueryExecutionsErrorBody]`
- **Error**: `ListQueryExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListQueryExecutionsOrStr` | `amazon_athena/models/enums/x_amz_target_list_query_executions.py` |
| `ListQueryExecutionsErrorBody` | `amazon_athena/errors/list_query_executions_error.py` |

### client.query_executions.start_query_execution

- **Route**: `POST /#StartQueryExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_query_execution(x_amz_target: XAmzTargetStartQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartQueryExecutionErrorBody]`
- **Error**: `StartQueryExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartQueryExecutionOrStr` | `amazon_athena/models/enums/x_amz_target_start_query_execution.py` |
| `StartQueryExecutionErrorBody` | `amazon_athena/errors/start_query_execution_error.py` |

### client.query_executions.stop_query_execution

- **Route**: `POST /#StopQueryExecution`
- **Auth**: `sigv4`
- **Signature**: `def stop_query_execution(x_amz_target: XAmzTargetStopQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopQueryExecutionErrorBody]`
- **Error**: `StopQueryExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopQueryExecutionOrStr` | `amazon_athena/models/enums/x_amz_target_stop_query_execution.py` |
| `StopQueryExecutionErrorBody` | `amazon_athena/errors/stop_query_execution_error.py` |

