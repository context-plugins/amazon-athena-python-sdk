<!-- Generated file — do not edit; regenerated with the SDK. -->

# Databases — operations

Accessor: `client.databases` · Source: `amazon_athena/apis/databases.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.databases.get_database

- **Route**: `POST /#GetDatabase`
- **Auth**: `sigv4`
- **Signature**: `def get_database(x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDatabaseErrorBody]`
- **Error**: `GetDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaDatabasesApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_databases_api.py` |
| `GetDatabaseErrorBody` | `amazon_athena/errors/get_database_error.py` |

### client.databases.list_databases

- **Route**: `POST /#ListDatabases`
- **Auth**: `sigv4`
- **Signature**: `def list_databases(x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDatabasesErrorBody]`
- **Error**: `ListDatabasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDatabasesOrStr` | `amazon_athena/models/enums/x_amz_target_list_databases.py` |
| `ListDatabasesErrorBody` | `amazon_athena/errors/list_databases_error.py` |

