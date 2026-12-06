<!-- Generated file — do not edit; regenerated with the SDK. -->

# Session — operations

Accessor: `client.session` · Source: `amazon_athena/apis/session.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.session.get_session

- **Route**: `POST /#GetSession`
- **Auth**: `sigv4`
- **Signature**: `def get_session(x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionErrorBody]`
- **Error**: `GetSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonAthenaSessionApiOrStr` | `amazon_athena/models/enums/x_amz_target_amazon_athena_session_api.py` |
| `GetSessionErrorBody` | `amazon_athena/errors/get_session_error.py` |

### client.session.list_sessions

- **Route**: `POST /#ListSessions`
- **Auth**: `sigv4`
- **Signature**: `def list_sessions(x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSessionsErrorBody]`
- **Error**: `ListSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSessionsOrStr` | `amazon_athena/models/enums/x_amz_target_list_sessions.py` |
| `ListSessionsErrorBody` | `amazon_athena/errors/list_sessions_error.py` |

### client.session.start_session

- **Route**: `POST /#StartSession`
- **Auth**: `sigv4`
- **Signature**: `def start_session(x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSessionErrorBody]`
- **Error**: `StartSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSessionOrStr` | `amazon_athena/models/enums/x_amz_target_start_session.py` |
| `StartSessionErrorBody` | `amazon_athena/errors/start_session_error.py` |

