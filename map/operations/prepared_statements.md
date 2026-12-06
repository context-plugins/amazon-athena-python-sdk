<!-- Generated file — do not edit; regenerated with the SDK. -->

# PreparedStatements — operations

Accessor: `client.prepared_statements` · Source: `amazon_athena/apis/prepared_statements.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.prepared_statements.batch_get_prepared_statement

- **Route**: `POST /#BatchGetPreparedStatement`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_prepared_statement(x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetPreparedStatementErrorBody]`
- **Error**: `BatchGetPreparedStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaPreparedStatementsApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_prepared_statements_api.py` |
| `BatchGetPreparedStatementErrorBody` | `amazon_athena/errors/batch_get_prepared_statement_error.py` |

### client.prepared_statements.create_prepared_statement

- **Route**: `POST /#CreatePreparedStatement`
- **Auth**: `sigv4`
- **Signature**: `def create_prepared_statement(x_amz_target: XAmzTargetCreatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePreparedStatementErrorBody]`
- **Error**: `CreatePreparedStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePreparedStatementOrStr` | `amazon_athena/models/enums/x_amz_target_create_prepared_statement.py` |
| `CreatePreparedStatementErrorBody` | `amazon_athena/errors/create_prepared_statement_error.py` |

### client.prepared_statements.delete_prepared_statement

- **Route**: `POST /#DeletePreparedStatement`
- **Auth**: `sigv4`
- **Signature**: `def delete_prepared_statement(x_amz_target: XAmzTargetDeletePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePreparedStatementErrorBody]`
- **Error**: `DeletePreparedStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePreparedStatementOrStr` | `amazon_athena/models/enums/x_amz_target_delete_prepared_statement.py` |
| `DeletePreparedStatementErrorBody` | `amazon_athena/errors/delete_prepared_statement_error.py` |

### client.prepared_statements.get_prepared_statement

- **Route**: `POST /#GetPreparedStatement`
- **Auth**: `sigv4`
- **Signature**: `def get_prepared_statement(x_amz_target: XAmzTargetGetPreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPreparedStatementErrorBody]`
- **Error**: `GetPreparedStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPreparedStatementOrStr` | `amazon_athena/models/enums/x_amz_target_get_prepared_statement.py` |
| `GetPreparedStatementErrorBody` | `amazon_athena/errors/get_prepared_statement_error.py` |

### client.prepared_statements.list_prepared_statements

- **Route**: `POST /#ListPreparedStatements`
- **Auth**: `sigv4`
- **Signature**: `def list_prepared_statements(x_amz_target: XAmzTargetListPreparedStatementsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPreparedStatementsErrorBody]`
- **Error**: `ListPreparedStatementsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPreparedStatementsOrStr` | `amazon_athena/models/enums/x_amz_target_list_prepared_statements.py` |
| `ListPreparedStatementsErrorBody` | `amazon_athena/errors/list_prepared_statements_error.py` |

### client.prepared_statements.update_prepared_statement

- **Route**: `POST /#UpdatePreparedStatement`
- **Auth**: `sigv4`
- **Signature**: `def update_prepared_statement(x_amz_target: XAmzTargetUpdatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePreparedStatementErrorBody]`
- **Error**: `UpdatePreparedStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePreparedStatementOrStr` | `amazon_athena/models/enums/x_amz_target_update_prepared_statement.py` |
| `UpdatePreparedStatementErrorBody` | `amazon_athena/errors/update_prepared_statement_error.py` |

