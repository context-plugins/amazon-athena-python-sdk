<!-- Generated file — do not edit; regenerated with the SDK. -->

# TableMetadataApi — operations

Accessor: `client.table_metadata_api` · Source: `amazon_athena/apis/table_metadata_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.table_metadata_api.get_table_metadata

- **Route**: `POST /#GetTableMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_table_metadata(x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTableMetadataErrorBody]`
- **Error**: `GetTableMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaTableMetadataApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_table_metadata_api.py` |
| `GetTableMetadataErrorBody` | `amazon_athena/errors/get_table_metadata_error.py` |

### client.table_metadata_api.list_table_metadata

- **Route**: `POST /#ListTableMetadata`
- **Auth**: `sigv4`
- **Signature**: `def list_table_metadata(x_amz_target: XAmzTargetListTableMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTableMetadataErrorBody]`
- **Error**: `ListTableMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTableMetadataOrStr` | `amazon_athena/models/enums/x_amz_target_list_table_metadata.py` |
| `ListTableMetadataErrorBody` | `amazon_athena/errors/list_table_metadata_error.py` |

