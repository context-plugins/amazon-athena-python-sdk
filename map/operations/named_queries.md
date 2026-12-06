<!-- Generated file — do not edit; regenerated with the SDK. -->

# NamedQueries — operations

Accessor: `client.named_queries` · Source: `amazon_athena/apis/named_queries.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.named_queries.batch_get_named_query

- **Route**: `POST /#BatchGetNamedQuery`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_named_query(x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetNamedQueryErrorBody]`
- **Error**: `BatchGetNamedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaNamedQueriesApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_named_queries_api.py` |
| `BatchGetNamedQueryErrorBody` | `amazon_athena/errors/batch_get_named_query_error.py` |

### client.named_queries.create_named_query

- **Route**: `POST /#CreateNamedQuery`
- **Auth**: `sigv4`
- **Signature**: `def create_named_query(x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateNamedQueryErrorBody]`
- **Error**: `CreateNamedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateNamedQueryOrStr` | `amazon_athena/models/enums/x_amz_target_create_named_query.py` |
| `CreateNamedQueryErrorBody` | `amazon_athena/errors/create_named_query_error.py` |

### client.named_queries.delete_named_query

- **Route**: `POST /#DeleteNamedQuery`
- **Auth**: `sigv4`
- **Signature**: `def delete_named_query(x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNamedQueryErrorBody]`
- **Error**: `DeleteNamedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteNamedQueryOrStr` | `amazon_athena/models/enums/x_amz_target_delete_named_query.py` |
| `DeleteNamedQueryErrorBody` | `amazon_athena/errors/delete_named_query_error.py` |

### client.named_queries.get_named_query

- **Route**: `POST /#GetNamedQuery`
- **Auth**: `sigv4`
- **Signature**: `def get_named_query(x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetNamedQueryErrorBody]`
- **Error**: `GetNamedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetNamedQueryOrStr` | `amazon_athena/models/enums/x_amz_target_get_named_query.py` |
| `GetNamedQueryErrorBody` | `amazon_athena/errors/get_named_query_error.py` |

### client.named_queries.list_named_queries

- **Route**: `POST /#ListNamedQueries`
- **Auth**: `sigv4`
- **Signature**: `def list_named_queries(x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNamedQueriesErrorBody]`
- **Error**: `ListNamedQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNamedQueriesOrStr` | `amazon_athena/models/enums/x_amz_target_list_named_queries.py` |
| `ListNamedQueriesErrorBody` | `amazon_athena/errors/list_named_queries_error.py` |

### client.named_queries.update_named_query

- **Route**: `POST /#UpdateNamedQuery`
- **Auth**: `sigv4`
- **Signature**: `def update_named_query(x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNamedQueryErrorBody]`
- **Error**: `UpdateNamedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNamedQueryOrStr` | `amazon_athena/models/enums/x_amz_target_update_named_query.py` |
| `UpdateNamedQueryErrorBody` | `amazon_athena/errors/update_named_query_error.py` |

