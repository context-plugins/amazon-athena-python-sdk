<!-- Generated file — do not edit; regenerated with the SDK. -->

# SystemTableConfiguration — operations

Accessor: `client.system_table_configuration` · Source: `amazon_athena/apis/system_table_configuration.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system_table_configuration.create_system_table_configuration

- **Route**: `POST /#CreateSystemTableConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def create_system_table_configuration(x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSystemTableConfigurationErrorBody]`
- **Error**: `CreateSystemTableConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_system_table_configuration_api.py` |
| `CreateSystemTableConfigurationErrorBody` | `amazon_athena/errors/create_system_table_configuration_error.py` |

### client.system_table_configuration.delete_system_table_configuration

- **Route**: `POST /#DeleteSystemTableConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_system_table_configuration(x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSystemTableConfigurationErrorBody]`
- **Error**: `DeleteSystemTableConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSystemTableConfigurationOrStr` | `amazon_athena/models/enums/x_amz_target_delete_system_table_configuration.py` |
| `DeleteSystemTableConfigurationErrorBody` | `amazon_athena/errors/delete_system_table_configuration_error.py` |

### client.system_table_configuration.get_system_table_configuration

- **Route**: `POST /#GetSystemTableConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_system_table_configuration(x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSystemTableConfigurationErrorBody]`
- **Error**: `GetSystemTableConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSystemTableConfigurationOrStr` | `amazon_athena/models/enums/x_amz_target_get_system_table_configuration.py` |
| `GetSystemTableConfigurationErrorBody` | `amazon_athena/errors/get_system_table_configuration_error.py` |

### client.system_table_configuration.update_system_table_configuration

- **Route**: `POST /#UpdateSystemTableConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_system_table_configuration(x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSystemTableConfigurationErrorBody]`
- **Error**: `UpdateSystemTableConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSystemTableConfigurationOrStr` | `amazon_athena/models/enums/x_amz_target_update_system_table_configuration.py` |
| `UpdateSystemTableConfigurationErrorBody` | `amazon_athena/errors/update_system_table_configuration_error.py` |

