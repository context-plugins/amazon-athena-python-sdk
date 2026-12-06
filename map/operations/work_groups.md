<!-- Generated file — do not edit; regenerated with the SDK. -->

# WorkGroups — operations

Accessor: `client.work_groups` · Source: `amazon_athena/apis/work_groups.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.work_groups.create_work_group

- **Route**: `POST /#CreateWorkGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_work_group(x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateWorkGroupErrorBody]`
- **Error**: `CreateWorkGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaWorkGroupsApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_work_groups_api.py` |
| `CreateWorkGroupErrorBody` | `amazon_athena/errors/create_work_group_error.py` |

### client.work_groups.delete_work_group

- **Route**: `POST /#DeleteWorkGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_work_group(x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWorkGroupErrorBody]`
- **Error**: `DeleteWorkGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteWorkGroupOrStr` | `amazon_athena/models/enums/x_amz_target_delete_work_group.py` |
| `DeleteWorkGroupErrorBody` | `amazon_athena/errors/delete_work_group_error.py` |

### client.work_groups.get_work_group

- **Route**: `POST /#GetWorkGroup`
- **Auth**: `sigv4`
- **Signature**: `def get_work_group(x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetWorkGroupErrorBody]`
- **Error**: `GetWorkGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetWorkGroupOrStr` | `amazon_athena/models/enums/x_amz_target_get_work_group.py` |
| `GetWorkGroupErrorBody` | `amazon_athena/errors/get_work_group_error.py` |

### client.work_groups.list_work_groups

- **Route**: `POST /#ListWorkGroups`
- **Auth**: `sigv4`
- **Signature**: `def list_work_groups(x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWorkGroupsErrorBody]`
- **Error**: `ListWorkGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWorkGroupsOrStr` | `amazon_athena/models/enums/x_amz_target_list_work_groups.py` |
| `ListWorkGroupsErrorBody` | `amazon_athena/errors/list_work_groups_error.py` |

### client.work_groups.update_work_group

- **Route**: `POST /#UpdateWorkGroup`
- **Auth**: `sigv4`
- **Signature**: `def update_work_group(x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateWorkGroupErrorBody]`
- **Error**: `UpdateWorkGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateWorkGroupOrStr` | `amazon_athena/models/enums/x_amz_target_update_work_group.py` |
| `UpdateWorkGroupErrorBody` | `amazon_athena/errors/update_work_group_error.py` |

