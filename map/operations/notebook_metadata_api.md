<!-- Generated file — do not edit; regenerated with the SDK. -->

# NotebookMetadataApi — operations

Accessor: `client.notebook_metadata_api` · Source: `amazon_athena/apis/notebook_metadata_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notebook_metadata_api.get_notebook_metadata

- **Route**: `POST /#GetNotebookMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_notebook_metadata(x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetNotebookMetadataErrorBody]`
- **Error**: `GetNotebookMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaNotebookMetadataApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_notebook_metadata_api.py` |
| `GetNotebookMetadataErrorBody` | `amazon_athena/errors/get_notebook_metadata_error.py` |

### client.notebook_metadata_api.list_notebook_metadata

- **Route**: `POST /#ListNotebookMetadata`
- **Auth**: `sigv4`
- **Signature**: `def list_notebook_metadata(x_amz_target: XAmzTargetListNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNotebookMetadataErrorBody]`
- **Error**: `ListNotebookMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNotebookMetadataOrStr` | `amazon_athena/models/enums/x_amz_target_list_notebook_metadata.py` |
| `ListNotebookMetadataErrorBody` | `amazon_athena/errors/list_notebook_metadata_error.py` |

### client.notebook_metadata_api.update_notebook_metadata

- **Route**: `POST /#UpdateNotebookMetadata`
- **Auth**: `sigv4`
- **Signature**: `def update_notebook_metadata(x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNotebookMetadataErrorBody]`
- **Error**: `UpdateNotebookMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNotebookMetadataOrStr` | `amazon_athena/models/enums/x_amz_target_update_notebook_metadata.py` |
| `UpdateNotebookMetadataErrorBody` | `amazon_athena/errors/update_notebook_metadata_error.py` |

