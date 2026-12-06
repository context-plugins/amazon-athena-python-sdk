<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notebook — operations

Accessor: `client.notebook` · Source: `amazon_athena/apis/notebook.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notebook.create_notebook

- **Route**: `POST /#CreateNotebook`
- **Auth**: `sigv4`
- **Signature**: `def create_notebook(x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateNotebookErrorBody]`
- **Error**: `CreateNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaNotebookApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_notebook_api.py` |
| `CreateNotebookErrorBody` | `amazon_athena/errors/create_notebook_error.py` |

### client.notebook.delete_notebook

- **Route**: `POST /#DeleteNotebook`
- **Auth**: `sigv4`
- **Signature**: `def delete_notebook(x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNotebookErrorBody]`
- **Error**: `DeleteNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteNotebookOrStr` | `amazon_athena/models/enums/x_amz_target_delete_notebook.py` |
| `DeleteNotebookErrorBody` | `amazon_athena/errors/delete_notebook_error.py` |

### client.notebook.export_notebook

- **Route**: `POST /#ExportNotebook`
- **Auth**: `sigv4`
- **Signature**: `def export_notebook(x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportNotebookErrorBody]`
- **Error**: `ExportNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportNotebookOrStr` | `amazon_athena/models/enums/x_amz_target_export_notebook.py` |
| `ExportNotebookErrorBody` | `amazon_athena/errors/export_notebook_error.py` |

### client.notebook.import_notebook

- **Route**: `POST /#ImportNotebook`
- **Auth**: `sigv4`
- **Signature**: `def import_notebook(x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportNotebookErrorBody]`
- **Error**: `ImportNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportNotebookOrStr` | `amazon_athena/models/enums/x_amz_target_import_notebook.py` |
| `ImportNotebookErrorBody` | `amazon_athena/errors/import_notebook_error.py` |

### client.notebook.update_notebook

- **Route**: `POST /#UpdateNotebook`
- **Auth**: `sigv4`
- **Signature**: `def update_notebook(x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNotebookErrorBody]`
- **Error**: `UpdateNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNotebookOrStr` | `amazon_athena/models/enums/x_amz_target_update_notebook.py` |
| `UpdateNotebookErrorBody` | `amazon_athena/errors/update_notebook_error.py` |

