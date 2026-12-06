<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataCatalogs — operations

Accessor: `client.data_catalogs` · Source: `amazon_athena/apis/data_catalogs.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_catalogs.create_data_catalog

- **Route**: `POST /#CreateDataCatalog`
- **Auth**: `sigv4`
- **Signature**: `def create_data_catalog(x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDataCatalogErrorBody]`
- **Error**: `CreateDataCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaDataCatalogsApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_data_catalogs_api.py` |
| `CreateDataCatalogErrorBody` | `amazon_athena/errors/create_data_catalog_error.py` |

### client.data_catalogs.delete_data_catalog

- **Route**: `POST /#DeleteDataCatalog`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_catalog(x_amz_target: XAmzTargetDeleteDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDataCatalogErrorBody]`
- **Error**: `DeleteDataCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDataCatalogOrStr` | `amazon_athena/models/enums/x_amz_target_delete_data_catalog.py` |
| `DeleteDataCatalogErrorBody` | `amazon_athena/errors/delete_data_catalog_error.py` |

### client.data_catalogs.get_data_catalog

- **Route**: `POST /#GetDataCatalog`
- **Auth**: `sigv4`
- **Signature**: `def get_data_catalog(x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDataCatalogErrorBody]`
- **Error**: `GetDataCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDataCatalogOrStr` | `amazon_athena/models/enums/x_amz_target_get_data_catalog.py` |
| `GetDataCatalogErrorBody` | `amazon_athena/errors/get_data_catalog_error.py` |

### client.data_catalogs.list_data_catalogs

- **Route**: `POST /#ListDataCatalogs`
- **Auth**: `sigv4`
- **Signature**: `def list_data_catalogs(x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDataCatalogsErrorBody]`
- **Error**: `ListDataCatalogsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDataCatalogsOrStr` | `amazon_athena/models/enums/x_amz_target_list_data_catalogs.py` |
| `ListDataCatalogsErrorBody` | `amazon_athena/errors/list_data_catalogs_error.py` |

### client.data_catalogs.update_data_catalog

- **Route**: `POST /#UpdateDataCatalog`
- **Auth**: `sigv4`
- **Signature**: `def update_data_catalog(x_amz_target: XAmzTargetUpdateDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDataCatalogErrorBody]`
- **Error**: `UpdateDataCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDataCatalogOrStr` | `amazon_athena/models/enums/x_amz_target_update_data_catalog.py` |
| `UpdateDataCatalogErrorBody` | `amazon_athena/errors/update_data_catalog_error.py` |

