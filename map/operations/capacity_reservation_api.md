<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityReservationApi — operations

Accessor: `client.capacity_reservation_api` · Source: `amazon_athena/apis/capacity_reservation_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_reservation_api.cancel_capacity_reservation

- **Route**: `POST /#CancelCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def cancel_capacity_reservation(x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelCapacityReservationErrorBody]`
- **Error**: `CancelCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaCapacityReservationApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_capacity_reservation_api.py` |
| `CancelCapacityReservationErrorBody` | `amazon_athena/errors/cancel_capacity_reservation_error.py` |

### client.capacity_reservation_api.create_capacity_reservation

- **Route**: `POST /#CreateCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def create_capacity_reservation(x_amz_target: XAmzTargetCreateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCapacityReservationErrorBody]`
- **Error**: `CreateCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCapacityReservationOrStr` | `amazon_athena/models/enums/x_amz_target_create_capacity_reservation.py` |
| `CreateCapacityReservationErrorBody` | `amazon_athena/errors/create_capacity_reservation_error.py` |

### client.capacity_reservation_api.delete_capacity_reservation

- **Route**: `POST /#DeleteCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def delete_capacity_reservation(x_amz_target: XAmzTargetDeleteCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCapacityReservationErrorBody]`
- **Error**: `DeleteCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCapacityReservationOrStr` | `amazon_athena/models/enums/x_amz_target_delete_capacity_reservation.py` |
| `DeleteCapacityReservationErrorBody` | `amazon_athena/errors/delete_capacity_reservation_error.py` |

### client.capacity_reservation_api.get_capacity_reservation

- **Route**: `POST /#GetCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def get_capacity_reservation(x_amz_target: XAmzTargetGetCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCapacityReservationErrorBody]`
- **Error**: `GetCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCapacityReservationOrStr` | `amazon_athena/models/enums/x_amz_target_get_capacity_reservation.py` |
| `GetCapacityReservationErrorBody` | `amazon_athena/errors/get_capacity_reservation_error.py` |

### client.capacity_reservation_api.list_capacity_reservations

- **Route**: `POST /#ListCapacityReservations`
- **Auth**: `sigv4`
- **Signature**: `def list_capacity_reservations(x_amz_target: XAmzTargetListCapacityReservationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCapacityReservationsErrorBody]`
- **Error**: `ListCapacityReservationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCapacityReservationsOrStr` | `amazon_athena/models/enums/x_amz_target_list_capacity_reservations.py` |
| `ListCapacityReservationsErrorBody` | `amazon_athena/errors/list_capacity_reservations_error.py` |

### client.capacity_reservation_api.update_capacity_reservation

- **Route**: `POST /#UpdateCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def update_capacity_reservation(x_amz_target: XAmzTargetUpdateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCapacityReservationErrorBody]`
- **Error**: `UpdateCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCapacityReservationOrStr` | `amazon_athena/models/enums/x_amz_target_update_capacity_reservation.py` |
| `UpdateCapacityReservationErrorBody` | `amazon_athena/errors/update_capacity_reservation_error.py` |

