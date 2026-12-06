<!-- Generated file — do not edit; regenerated with the SDK. -->

# CalculationExecution — operations

Accessor: `client.calculation_execution` · Source: `amazon_athena/apis/calculation_execution.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calculation_execution.get_calculation_execution

- **Route**: `POST /#GetCalculationExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_calculation_execution(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCalculationExecutionErrorBody]`
- **Error**: `GetCalculationExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_athena/models/enums/x_amz_target.py` |
| `GetCalculationExecutionErrorBody` | `amazon_athena/errors/get_calculation_execution_error.py` |

### client.calculation_execution.list_calculation_executions

- **Route**: `POST /#ListCalculationExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_calculation_executions(x_amz_target: XAmzTargetListCalculationExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCalculationExecutionsErrorBody]`
- **Error**: `ListCalculationExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCalculationExecutionsOrStr` | `amazon_athena/models/enums/x_amz_target_list_calculation_executions.py` |
| `ListCalculationExecutionsErrorBody` | `amazon_athena/errors/list_calculation_executions_error.py` |

### client.calculation_execution.start_calculation_execution

- **Route**: `POST /#StartCalculationExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_calculation_execution(x_amz_target: XAmzTargetStartCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartCalculationExecutionErrorBody]`
- **Error**: `StartCalculationExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartCalculationExecutionOrStr` | `amazon_athena/models/enums/x_amz_target_start_calculation_execution.py` |
| `StartCalculationExecutionErrorBody` | `amazon_athena/errors/start_calculation_execution_error.py` |

### client.calculation_execution.stop_calculation_execution

- **Route**: `POST /#StopCalculationExecution`
- **Auth**: `sigv4`
- **Signature**: `def stop_calculation_execution(x_amz_target: XAmzTargetStopCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopCalculationExecutionErrorBody]`
- **Error**: `StopCalculationExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopCalculationExecutionOrStr` | `amazon_athena/models/enums/x_amz_target_stop_calculation_execution.py` |
| `StopCalculationExecutionErrorBody` | `amazon_athena/errors/stop_calculation_execution_error.py` |

