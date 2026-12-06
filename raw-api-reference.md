# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonAthenaClient](amazon_athena/client.py)

## CalculationExecution

> Source: [CalculationExecution](amazon_athena/apis/calculation_execution.py)

<details>
<summary><code>def get_calculation_execution(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCalculationExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a previously submitted calculation execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calculation_execution.with_raw_response.get_calculation_execution(
    XAmzTarget.AMAZON_ATHENA_GET_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionErrorBody
```

**Async**

```python
result = await async_client.calculation_execution.with_raw_response.get_calculation_execution(
    XAmzTarget.AMAZON_ATHENA_GET_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_athena/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetCalculationExecutionErrorBody](amazon_athena/errors/get_calculation_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCalculationExecutionErrorBody](amazon_athena/errors/get_calculation_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_calculation_executions(x_amz_target: XAmzTargetListCalculationExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCalculationExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the calculations that have been submitted to a session in descending order. Newer calculations are listed first; older calculations are listed later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calculation_execution.with_raw_response.list_calculation_executions(
    XAmzTargetListCalculationExecutions.AMAZON_ATHENA_LIST_CALCULATION_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCalculationExecutionsErrorBody
```

**Async**

```python
result = await async_client.calculation_execution.with_raw_response.list_calculation_executions(
    XAmzTargetListCalculationExecutions.AMAZON_ATHENA_LIST_CALCULATION_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCalculationExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCalculationExecutionsOrStr](amazon_athena/models/enums/x_amz_target_list_calculation_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListCalculationExecutionsErrorBody](amazon_athena/errors/list_calculation_executions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCalculationExecutionsErrorBody](amazon_athena/errors/list_calculation_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_calculation_execution(x_amz_target: XAmzTargetStartCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartCalculationExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits calculations for execution within a session. You can supply the code to run as an inline code block within the request. The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calculation_execution.with_raw_response.start_calculation_execution(
    XAmzTargetStartCalculationExecution.AMAZON_ATHENA_START_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCalculationExecutionErrorBody
```

**Async**

```python
result = await async_client.calculation_execution.with_raw_response.start_calculation_execution(
    XAmzTargetStartCalculationExecution.AMAZON_ATHENA_START_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCalculationExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartCalculationExecutionOrStr](amazon_athena/models/enums/x_amz_target_start_calculation_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [StartCalculationExecutionErrorBody](amazon_athena/errors/start_calculation_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartCalculationExecutionErrorBody](amazon_athena/errors/start_calculation_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_calculation_execution(x_amz_target: XAmzTargetStopCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopCalculationExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests the cancellation of a calculation. A StopCalculationExecution call on a calculation that is already in a terminal state (for example, STOPPED, FAILED, or COMPLETED) succeeds but has no effect. Cancelling a calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider terminating the session in which the calculation is running.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calculation_execution.with_raw_response.stop_calculation_execution(
    XAmzTargetStopCalculationExecution.AMAZON_ATHENA_STOP_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCalculationExecutionErrorBody
```

**Async**

```python
result = await async_client.calculation_execution.with_raw_response.stop_calculation_execution(
    XAmzTargetStopCalculationExecution.AMAZON_ATHENA_STOP_CALCULATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCalculationExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopCalculationExecutionOrStr](amazon_athena/models/enums/x_amz_target_stop_calculation_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [StopCalculationExecutionErrorBody](amazon_athena/errors/stop_calculation_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopCalculationExecutionErrorBody](amazon_athena/errors/stop_calculation_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CapacityReservationApi

> Source: [CapacityReservationApi](amazon_athena/apis/capacity_reservation_api.py)

<details>
<summary><code>def cancel_capacity_reservation(x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation that has been cancelled, but you can refer to its tags and view it for historical reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.cancel_capacity_reservation(
    XAmzTargetAmazonAthenaCapacityReservationApi.AMAZON_ATHENA_CANCEL_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.cancel_capacity_reservation(
    XAmzTargetAmazonAthenaCapacityReservationApi.AMAZON_ATHENA_CANCEL_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaCapacityReservationApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_capacity_reservation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CancelCapacityReservationErrorBody](amazon_athena/errors/cancel_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelCapacityReservationErrorBody](amazon_athena/errors/cancel_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_capacity_reservation(x_amz_target: XAmzTargetCreateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a capacity reservation with the specified name and number of requested data processing units.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.create_capacity_reservation(
    XAmzTargetCreateCapacityReservation.AMAZON_ATHENA_CREATE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.create_capacity_reservation(
    XAmzTargetCreateCapacityReservation.AMAZON_ATHENA_CREATE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCapacityReservationOrStr](amazon_athena/models/enums/x_amz_target_create_capacity_reservation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateCapacityReservationErrorBody](amazon_athena/errors/create_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCapacityReservationErrorBody](amazon_athena/errors/create_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_capacity_reservation(x_amz_target: XAmzTargetDeleteCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A deleted reservation cannot be called by GetCapacityReservation, and deleted reservations do not appear in the output of ListCapacityReservations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.delete_capacity_reservation(
    XAmzTargetDeleteCapacityReservation.AMAZON_ATHENA_DELETE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.delete_capacity_reservation(
    XAmzTargetDeleteCapacityReservation.AMAZON_ATHENA_DELETE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCapacityReservationOrStr](amazon_athena/models/enums/x_amz_target_delete_capacity_reservation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteCapacityReservationErrorBody](amazon_athena/errors/delete_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCapacityReservationErrorBody](amazon_athena/errors/delete_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_capacity_reservation(x_amz_target: XAmzTargetGetCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the capacity reservation with the specified name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.get_capacity_reservation(
    XAmzTargetGetCapacityReservation.AMAZON_ATHENA_GET_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.get_capacity_reservation(
    XAmzTargetGetCapacityReservation.AMAZON_ATHENA_GET_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCapacityReservationOrStr](amazon_athena/models/enums/x_amz_target_get_capacity_reservation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetCapacityReservationErrorBody](amazon_athena/errors/get_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCapacityReservationErrorBody](amazon_athena/errors/get_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_capacity_reservations(x_amz_target: XAmzTargetListCapacityReservationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCapacityReservationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the capacity reservations for the current account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.list_capacity_reservations(
    XAmzTargetListCapacityReservations.AMAZON_ATHENA_LIST_CAPACITY_RESERVATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCapacityReservationsErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.list_capacity_reservations(
    XAmzTargetListCapacityReservations.AMAZON_ATHENA_LIST_CAPACITY_RESERVATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCapacityReservationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCapacityReservationsOrStr](amazon_athena/models/enums/x_amz_target_list_capacity_reservations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListCapacityReservationsErrorBody](amazon_athena/errors/list_capacity_reservations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCapacityReservationsErrorBody](amazon_athena/errors/list_capacity_reservations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_capacity_reservation(x_amz_target: XAmzTargetUpdateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the number of requested data processing units for the capacity reservation with the specified name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_reservation_api.with_raw_response.update_capacity_reservation(
    XAmzTargetUpdateCapacityReservation.AMAZON_ATHENA_UPDATE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.capacity_reservation_api.with_raw_response.update_capacity_reservation(
    XAmzTargetUpdateCapacityReservation.AMAZON_ATHENA_UPDATE_CAPACITY_RESERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCapacityReservationOrStr](amazon_athena/models/enums/x_amz_target_update_capacity_reservation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateCapacityReservationErrorBody](amazon_athena/errors/update_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCapacityReservationErrorBody](amazon_athena/errors/update_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataCatalogs

> Source: [DataCatalogs](amazon_athena/apis/data_catalogs.py)

<details>
<summary><code>def create_data_catalog(x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDataCatalogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to all users of the same Amazon Web Services account. For a FEDERATED catalog, this API operation creates the following resources. CFN Stack Name with a maximum length of 128 characters and prefix athenafederatedcatalog-CATALOG_NAME_SANITIZED with length 23 characters. Lambda Function Name with a maximum length of 64 characters and prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters. Glue Connection Name with a maximum length of 255 characters and a prefix athenafederatedcatalog_CATALOG_NAME_SANITIZED with length 23 characters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_catalogs.with_raw_response.create_data_catalog(
    XAmzTargetAmazonAthenaDataCatalogsApi.AMAZON_ATHENA_CREATE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataCatalogErrorBody
```

**Async**

```python
result = await async_client.data_catalogs.with_raw_response.create_data_catalog(
    XAmzTargetAmazonAthenaDataCatalogsApi.AMAZON_ATHENA_CREATE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaDataCatalogsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_data_catalogs_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateDataCatalogErrorBody](amazon_athena/errors/create_data_catalog_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDataCatalogErrorBody](amazon_athena/errors/create_data_catalog_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_catalog(x_amz_target: XAmzTargetDeleteDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDataCatalogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a data catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_catalogs.with_raw_response.delete_data_catalog(
    XAmzTargetDeleteDataCatalog.AMAZON_ATHENA_DELETE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataCatalogErrorBody
```

**Async**

```python
result = await async_client.data_catalogs.with_raw_response.delete_data_catalog(
    XAmzTargetDeleteDataCatalog.AMAZON_ATHENA_DELETE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDataCatalogOrStr](amazon_athena/models/enums/x_amz_target_delete_data_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteDataCatalogErrorBody](amazon_athena/errors/delete_data_catalog_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDataCatalogErrorBody](amazon_athena/errors/delete_data_catalog_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_catalog(x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDataCatalogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the specified data catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_catalogs.with_raw_response.get_data_catalog(
    XAmzTargetGetDataCatalog.AMAZON_ATHENA_GET_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataCatalogErrorBody
```

**Async**

```python
result = await async_client.data_catalogs.with_raw_response.get_data_catalog(
    XAmzTargetGetDataCatalog.AMAZON_ATHENA_GET_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDataCatalogOrStr](amazon_athena/models/enums/x_amz_target_get_data_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetDataCatalogErrorBody](amazon_athena/errors/get_data_catalog_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDataCatalogErrorBody](amazon_athena/errors/get_data_catalog_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_catalogs(x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDataCatalogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the data catalogs in the current Amazon Web Services account. In the Athena console, data catalogs are listed as "data sources" on the Data sources page under the Data source name column.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_catalogs.with_raw_response.list_data_catalogs(
    XAmzTargetListDataCatalogs.AMAZON_ATHENA_LIST_DATA_CATALOGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataCatalogsErrorBody
```

**Async**

```python
result = await async_client.data_catalogs.with_raw_response.list_data_catalogs(
    XAmzTargetListDataCatalogs.AMAZON_ATHENA_LIST_DATA_CATALOGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataCatalogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDataCatalogsOrStr](amazon_athena/models/enums/x_amz_target_list_data_catalogs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListDataCatalogsErrorBody](amazon_athena/errors/list_data_catalogs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDataCatalogsErrorBody](amazon_athena/errors/list_data_catalogs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_catalog(x_amz_target: XAmzTargetUpdateDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDataCatalogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the data catalog that has the specified name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_catalogs.with_raw_response.update_data_catalog(
    XAmzTargetUpdateDataCatalog.AMAZON_ATHENA_UPDATE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataCatalogErrorBody
```

**Async**

```python
result = await async_client.data_catalogs.with_raw_response.update_data_catalog(
    XAmzTargetUpdateDataCatalog.AMAZON_ATHENA_UPDATE_DATA_CATALOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDataCatalogOrStr](amazon_athena/models/enums/x_amz_target_update_data_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateDataCatalogErrorBody](amazon_athena/errors/update_data_catalog_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDataCatalogErrorBody](amazon_athena/errors/update_data_catalog_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Databases

> Source: [Databases](amazon_athena/apis/databases.py)

<details>
<summary><code>def get_database(x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a database object for the specified database and data catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.databases.with_raw_response.get_database(XAmzTargetAmazonAthenaDatabasesApi.AMAZON_ATHENA_GET_DATABASE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatabaseErrorBody
```

**Async**

```python
result = await async_client.databases.with_raw_response.get_database(
    XAmzTargetAmazonAthenaDatabasesApi.AMAZON_ATHENA_GET_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaDatabasesApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_databases_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetDatabaseErrorBody](amazon_athena/errors/get_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDatabaseErrorBody](amazon_athena/errors/get_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_databases(x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDatabasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the databases in the specified data catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.databases.with_raw_response.list_databases(XAmzTargetListDatabases.AMAZON_ATHENA_LIST_DATABASES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatabasesErrorBody
```

**Async**

```python
result = await async_client.databases.with_raw_response.list_databases(
    XAmzTargetListDatabases.AMAZON_ATHENA_LIST_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatabasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDatabasesOrStr](amazon_athena/models/enums/x_amz_target_list_databases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListDatabasesErrorBody](amazon_athena/errors/list_databases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDatabasesErrorBody](amazon_athena/errors/list_databases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NamedQueries

> Source: [NamedQueries](amazon_athena/apis/named_queries.py)

<details>
<summary><code>def batch_get_named_query(x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetNamedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be retrieved for a submitted query ID, information about the query ID submitted is listed under UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.batch_get_named_query(
    XAmzTargetAmazonAthenaNamedQueriesApi.AMAZON_ATHENA_BATCH_GET_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetNamedQueryErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.batch_get_named_query(
    XAmzTargetAmazonAthenaNamedQueriesApi.AMAZON_ATHENA_BATCH_GET_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetNamedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaNamedQueriesApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_named_queries_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [BatchGetNamedQueryErrorBody](amazon_athena/errors/batch_get_named_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetNamedQueryErrorBody](amazon_athena/errors/batch_get_named_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_named_query(x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateNamedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a named query in the specified workgroup. Requires that you have access to the workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.create_named_query(
    XAmzTargetCreateNamedQuery.AMAZON_ATHENA_CREATE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNamedQueryErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.create_named_query(
    XAmzTargetCreateNamedQuery.AMAZON_ATHENA_CREATE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNamedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateNamedQueryOrStr](amazon_athena/models/enums/x_amz_target_create_named_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateNamedQueryErrorBody](amazon_athena/errors/create_named_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateNamedQueryErrorBody](amazon_athena/errors/create_named_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_named_query(x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNamedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the named query if you have access to the workgroup in which the query was saved.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.delete_named_query(
    XAmzTargetDeleteNamedQuery.AMAZON_ATHENA_DELETE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNamedQueryErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.delete_named_query(
    XAmzTargetDeleteNamedQuery.AMAZON_ATHENA_DELETE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNamedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteNamedQueryOrStr](amazon_athena/models/enums/x_amz_target_delete_named_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteNamedQueryErrorBody](amazon_athena/errors/delete_named_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNamedQueryErrorBody](amazon_athena/errors/delete_named_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_named_query(x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetNamedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a single query. Requires that you have access to the workgroup in which the query was saved.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.get_named_query(XAmzTargetGetNamedQuery.AMAZON_ATHENA_GET_NAMED_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNamedQueryErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.get_named_query(
    XAmzTargetGetNamedQuery.AMAZON_ATHENA_GET_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNamedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetNamedQueryOrStr](amazon_athena/models/enums/x_amz_target_get_named_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetNamedQueryErrorBody](amazon_athena/errors/get_named_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetNamedQueryErrorBody](amazon_athena/errors/get_named_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_named_queries(x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListNamedQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.list_named_queries(
    XAmzTargetListNamedQueries.AMAZON_ATHENA_LIST_NAMED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNamedQueriesErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.list_named_queries(
    XAmzTargetListNamedQueries.AMAZON_ATHENA_LIST_NAMED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNamedQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNamedQueriesOrStr](amazon_athena/models/enums/x_amz_target_list_named_queries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListNamedQueriesErrorBody](amazon_athena/errors/list_named_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListNamedQueriesErrorBody](amazon_athena/errors/list_named_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_named_query(x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNamedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a NamedQuery object. The database or workgroup cannot be updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.named_queries.with_raw_response.update_named_query(
    XAmzTargetUpdateNamedQuery.AMAZON_ATHENA_UPDATE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNamedQueryErrorBody
```

**Async**

```python
result = await async_client.named_queries.with_raw_response.update_named_query(
    XAmzTargetUpdateNamedQuery.AMAZON_ATHENA_UPDATE_NAMED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNamedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNamedQueryOrStr](amazon_athena/models/enums/x_amz_target_update_named_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateNamedQueryErrorBody](amazon_athena/errors/update_named_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNamedQueryErrorBody](amazon_athena/errors/update_named_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Notebook

> Source: [Notebook](amazon_athena/apis/notebook.py)

<details>
<summary><code>def create_notebook(x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an empty ipynb file in the specified Apache Spark enabled workgroup. Throws an error if a file in the workgroup with the same name already exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook.with_raw_response.create_notebook(
    XAmzTargetAmazonAthenaNotebookApi.AMAZON_ATHENA_CREATE_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotebookErrorBody
```

**Async**

```python
result = await async_client.notebook.with_raw_response.create_notebook(
    XAmzTargetAmazonAthenaNotebookApi.AMAZON_ATHENA_CREATE_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaNotebookApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_notebook_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateNotebookErrorBody](amazon_athena/errors/create_notebook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateNotebookErrorBody](amazon_athena/errors/create_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_notebook(x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified notebook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook.with_raw_response.delete_notebook(XAmzTargetDeleteNotebook.AMAZON_ATHENA_DELETE_NOTEBOOK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotebookErrorBody
```

**Async**

```python
result = await async_client.notebook.with_raw_response.delete_notebook(
    XAmzTargetDeleteNotebook.AMAZON_ATHENA_DELETE_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteNotebookOrStr](amazon_athena/models/enums/x_amz_target_delete_notebook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteNotebookErrorBody](amazon_athena/errors/delete_notebook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNotebookErrorBody](amazon_athena/errors/delete_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_notebook(x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports the specified notebook and its metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook.with_raw_response.export_notebook(XAmzTargetExportNotebook.AMAZON_ATHENA_EXPORT_NOTEBOOK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportNotebookErrorBody
```

**Async**

```python
result = await async_client.notebook.with_raw_response.export_notebook(
    XAmzTargetExportNotebook.AMAZON_ATHENA_EXPORT_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportNotebookOrStr](amazon_athena/models/enums/x_amz_target_export_notebook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ExportNotebookErrorBody](amazon_athena/errors/export_notebook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportNotebookErrorBody](amazon_athena/errors/export_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_notebook(x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a single ipynb file to a Spark enabled workgroup. To import the notebook, the request must specify a value for either Payload or NoteBookS3LocationUri. If neither is specified or both are specified, an InvalidRequestException occurs. The maximum file size that can be imported is 10 megabytes. If an ipynb file with the same name already exists in the workgroup, throws an error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook.with_raw_response.import_notebook(XAmzTargetImportNotebook.AMAZON_ATHENA_IMPORT_NOTEBOOK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportNotebookErrorBody
```

**Async**

```python
result = await async_client.notebook.with_raw_response.import_notebook(
    XAmzTargetImportNotebook.AMAZON_ATHENA_IMPORT_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportNotebookOrStr](amazon_athena/models/enums/x_amz_target_import_notebook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ImportNotebookErrorBody](amazon_athena/errors/import_notebook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportNotebookErrorBody](amazon_athena/errors/import_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_notebook(x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the contents of a Spark notebook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook.with_raw_response.update_notebook(XAmzTargetUpdateNotebook.AMAZON_ATHENA_UPDATE_NOTEBOOK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookErrorBody
```

**Async**

```python
result = await async_client.notebook.with_raw_response.update_notebook(
    XAmzTargetUpdateNotebook.AMAZON_ATHENA_UPDATE_NOTEBOOK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNotebookOrStr](amazon_athena/models/enums/x_amz_target_update_notebook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateNotebookErrorBody](amazon_athena/errors/update_notebook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNotebookErrorBody](amazon_athena/errors/update_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NotebookMetadataApi

> Source: [NotebookMetadataApi](amazon_athena/apis/notebook_metadata_api.py)

<details>
<summary><code>def get_notebook_metadata(x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetNotebookMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves notebook metadata for the specified notebook ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_metadata_api.with_raw_response.get_notebook_metadata(
    XAmzTargetAmazonAthenaNotebookMetadataApi.AMAZON_ATHENA_GET_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookMetadataErrorBody
```

**Async**

```python
result = await async_client.notebook_metadata_api.with_raw_response.get_notebook_metadata(
    XAmzTargetAmazonAthenaNotebookMetadataApi.AMAZON_ATHENA_GET_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaNotebookMetadataApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_notebook_metadata_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetNotebookMetadataErrorBody](amazon_athena/errors/get_notebook_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetNotebookMetadataErrorBody](amazon_athena/errors/get_notebook_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notebook_metadata(x_amz_target: XAmzTargetListNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListNotebookMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the notebook files for the specified workgroup in paginated format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_metadata_api.with_raw_response.list_notebook_metadata(
    XAmzTargetListNotebookMetadata.AMAZON_ATHENA_LIST_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookMetadataErrorBody
```

**Async**

```python
result = await async_client.notebook_metadata_api.with_raw_response.list_notebook_metadata(
    XAmzTargetListNotebookMetadata.AMAZON_ATHENA_LIST_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNotebookMetadataOrStr](amazon_athena/models/enums/x_amz_target_list_notebook_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListNotebookMetadataErrorBody](amazon_athena/errors/list_notebook_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListNotebookMetadataErrorBody](amazon_athena/errors/list_notebook_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_notebook_metadata(x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNotebookMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the metadata for a notebook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_metadata_api.with_raw_response.update_notebook_metadata(
    XAmzTargetUpdateNotebookMetadata.AMAZON_ATHENA_UPDATE_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookMetadataErrorBody
```

**Async**

```python
result = await async_client.notebook_metadata_api.with_raw_response.update_notebook_metadata(
    XAmzTargetUpdateNotebookMetadata.AMAZON_ATHENA_UPDATE_NOTEBOOK_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNotebookMetadataOrStr](amazon_athena/models/enums/x_amz_target_update_notebook_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateNotebookMetadataErrorBody](amazon_athena/errors/update_notebook_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNotebookMetadataErrorBody](amazon_athena/errors/update_notebook_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_athena/apis/operations.py)

<details>
<summary><code>def create_presigned_notebook_url(x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePresignedNotebookUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access, CreatePresignedNotebookUrl must be called every 10 minutes to refresh the authentication token. For information about granting programmatic access, see Grant programmatic access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_presigned_notebook_url(
    XAmzTargetCreatePresignedNotebookUrl.AMAZON_ATHENA_CREATE_PRESIGNED_NOTEBOOK_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePresignedNotebookUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_presigned_notebook_url(
    XAmzTargetCreatePresignedNotebookUrl.AMAZON_ATHENA_CREATE_PRESIGNED_NOTEBOOK_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePresignedNotebookUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePresignedNotebookUrlOrStr](amazon_athena/models/enums/x_amz_target_create_presigned_notebook_url.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreatePresignedNotebookUrlErrorBody](amazon_athena/errors/create_presigned_notebook_url_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePresignedNotebookUrlErrorBody](amazon_athena/errors/create_presigned_notebook_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_calculation_execution_code(x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCalculationExecutionCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the unencrypted code that was executed for the calculation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_calculation_execution_code(
    XAmzTargetGetCalculationExecutionCode.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionCodeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_calculation_execution_code(
    XAmzTargetGetCalculationExecutionCode.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCalculationExecutionCodeOrStr](amazon_athena/models/enums/x_amz_target_get_calculation_execution_code.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetCalculationExecutionCodeErrorBody](amazon_athena/errors/get_calculation_execution_code_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCalculationExecutionCodeErrorBody](amazon_athena/errors/get_calculation_execution_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_calculation_execution_status(x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCalculationExecutionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of a current calculation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_calculation_execution_status(
    XAmzTargetGetCalculationExecutionStatus.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_calculation_execution_status(
    XAmzTargetGetCalculationExecutionStatus.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCalculationExecutionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCalculationExecutionStatusOrStr](amazon_athena/models/enums/x_amz_target_get_calculation_execution_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetCalculationExecutionStatusErrorBody](amazon_athena/errors/get_calculation_execution_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCalculationExecutionStatusErrorBody](amazon_athena/errors/get_calculation_execution_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_capacity_assignment_configuration(x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCapacityAssignmentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the capacity assignment configuration for a capacity reservation, if one exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_capacity_assignment_configuration(
    XAmzTargetGetCapacityAssignmentConfiguration.AMAZON_ATHENA_GET_CAPACITY_ASSIGNMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapacityAssignmentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_capacity_assignment_configuration(
    XAmzTargetGetCapacityAssignmentConfiguration.AMAZON_ATHENA_GET_CAPACITY_ASSIGNMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapacityAssignmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCapacityAssignmentConfigurationOrStr](amazon_athena/models/enums/x_amz_target_get_capacity_assignment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/get_capacity_assignment_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/get_capacity_assignment_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Streams the results of a single query execution specified by QueryExecutionId from the Athena query results location in Amazon S3. For more information, see Working with query results, recent queries, and output files in the Amazon Athena User Guide. This request does not execute the query but returns results. Use StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryResultsOrStr](amazon_athena/models/enums/x_amz_target_get_query_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetQueryResultsErrorBody](amazon_athena/errors/get_query_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryResultsErrorBody](amazon_athena/errors/get_query_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_runtime_statistics(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryRuntimeStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns query execution runtime statistics related to a single execution of a query if you have access to the workgroup in which the query ran. Statistics from the Timeline section of the response object are available as soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in the response (like stage-level input and output row count and data size) are updated asynchronously and may not be available immediately after a query completes or, in some cases, may not be returned. The non-timeline statistics are also not included when a query has row-level filters defined in Lake Formation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_runtime_statistics(
    XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryRuntimeStatisticsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_runtime_statistics(
    XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryRuntimeStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryRuntimeStatisticsOrStr](amazon_athena/models/enums/x_amz_target_get_query_runtime_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetQueryRuntimeStatisticsErrorBody](amazon_athena/errors/get_query_runtime_statistics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryRuntimeStatisticsErrorBody](amazon_athena/errors/get_query_runtime_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_dashboard(x_amz_target: XAmzTargetGetResourceDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourceDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Live UI/Persistence UI for a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_resource_dashboard(
    XAmzTargetGetResourceDashboard.AMAZON_ATHENA_GET_RESOURCE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDashboardErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_resource_dashboard(
    XAmzTargetGetResourceDashboard.AMAZON_ATHENA_GET_RESOURCE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourceDashboardOrStr](amazon_athena/models/enums/x_amz_target_get_resource_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetResourceDashboardErrorBody](amazon_athena/errors/get_resource_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourceDashboardErrorBody](amazon_athena/errors/get_resource_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_endpoint(x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSessionEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a connection endpoint and authentication token for a given session Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_session_endpoint(
    XAmzTargetGetSessionEndpoint.AMAZON_ATHENA_GET_SESSION_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionEndpointErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_session_endpoint(
    XAmzTargetGetSessionEndpoint.AMAZON_ATHENA_GET_SESSION_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSessionEndpointOrStr](amazon_athena/models/enums/x_amz_target_get_session_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetSessionEndpointErrorBody](amazon_athena/errors/get_session_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSessionEndpointErrorBody](amazon_athena/errors/get_session_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_status(x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSessionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the current status of a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_session_status(
    XAmzTargetGetSessionStatus.AMAZON_ATHENA_GET_SESSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_session_status(
    XAmzTargetGetSessionStatus.AMAZON_ATHENA_GET_SESSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSessionStatusOrStr](amazon_athena/models/enums/x_amz_target_get_session_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetSessionStatusErrorBody](amazon_athena/errors/get_session_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSessionStatusErrorBody](amazon_athena/errors/get_session_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_dpu_sizes(x_amz_target: XAmzTargetListApplicationDpuSizesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListApplicationDpuSizesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the supported DPU sizes for the supported application runtimes (for example, Athena notebook version 1).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_application_dpu_sizes(
    XAmzTargetListApplicationDpuSizes.AMAZON_ATHENA_LIST_APPLICATION_DPU_SIZES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationDpuSizesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_application_dpu_sizes(
    XAmzTargetListApplicationDpuSizes.AMAZON_ATHENA_LIST_APPLICATION_DPU_SIZES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationDpuSizesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationDpuSizesOrStr](amazon_athena/models/enums/x_amz_target_list_application_dpu_sizes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListApplicationDpuSizesErrorBody](amazon_athena/errors/list_application_dpu_sizes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListApplicationDpuSizesErrorBody](amazon_athena/errors/list_application_dpu_sizes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_engine_versions(x_amz_target: XAmzTargetListEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEngineVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of engine versions that are available to choose from, including the Auto option.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_engine_versions(
    XAmzTargetListEngineVersions.AMAZON_ATHENA_LIST_ENGINE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEngineVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_engine_versions(
    XAmzTargetListEngineVersions.AMAZON_ATHENA_LIST_ENGINE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEngineVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEngineVersionsOrStr](amazon_athena/models/enums/x_amz_target_list_engine_versions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListEngineVersionsErrorBody](amazon_athena/errors/list_engine_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEngineVersionsErrorBody](amazon_athena/errors/list_engine_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_executors(x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExecutorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists, in descending order, the executors that joined a session. Newer executors are listed first; older executors are listed later. The result can be optionally filtered by state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_executors(XAmzTargetListExecutors.AMAZON_ATHENA_LIST_EXECUTORS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExecutorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_executors(
    XAmzTargetListExecutors.AMAZON_ATHENA_LIST_EXECUTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExecutorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExecutorsOrStr](amazon_athena/models/enums/x_amz_target_list_executors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListExecutorsErrorBody](amazon_athena/errors/list_executors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExecutorsErrorBody](amazon_athena/errors/list_executors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notebook_sessions(x_amz_target: XAmzTargetListNotebookSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListNotebookSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists, in descending order, the sessions that have been created in a notebook that are in an active state like CREATING, CREATED, IDLE or BUSY. Newer sessions are listed first; older sessions are listed later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_notebook_sessions(
    XAmzTargetListNotebookSessions.AMAZON_ATHENA_LIST_NOTEBOOK_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_notebook_sessions(
    XAmzTargetListNotebookSessions.AMAZON_ATHENA_LIST_NOTEBOOK_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNotebookSessionsOrStr](amazon_athena/models/enums/x_amz_target_list_notebook_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListNotebookSessionsErrorBody](amazon_athena/errors/list_notebook_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListNotebookSessionsErrorBody](amazon_athena/errors/list_notebook_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_system_table_statuses(x_amz_target: XAmzTargetListSystemTableStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSystemTableStatusesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the system tables that the account-level configuration activates, along with whether each is currently enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_system_table_statuses(
    XAmzTargetListSystemTableStatuses.AMAZON_ATHENA_LIST_SYSTEM_TABLE_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSystemTableStatusesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_system_table_statuses(
    XAmzTargetListSystemTableStatuses.AMAZON_ATHENA_LIST_SYSTEM_TABLE_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSystemTableStatusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSystemTableStatusesOrStr](amazon_athena/models/enums/x_amz_target_list_system_table_statuses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListSystemTableStatusesErrorBody](amazon_athena/errors/list_system_table_statuses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSystemTableStatusesErrorBody](amazon_athena/errors/list_system_table_statuses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_capacity_assignment_configuration(x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutCapacityAssignmentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Puts a new capacity assignment configuration for a specified capacity reservation. If a capacity assignment configuration already exists for the capacity reservation, replaces the existing capacity assignment configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_capacity_assignment_configuration(
    XAmzTargetPutCapacityAssignmentConfiguration.AMAZON_ATHENA_PUT_CAPACITY_ASSIGNMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCapacityAssignmentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_capacity_assignment_configuration(
    XAmzTargetPutCapacityAssignmentConfiguration.AMAZON_ATHENA_PUT_CAPACITY_ASSIGNMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCapacityAssignmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutCapacityAssignmentConfigurationOrStr](amazon_athena/models/enums/x_amz_target_put_capacity_assignment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [PutCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/put_capacity_assignment_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/put_capacity_assignment_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag consists of a key and an optional value, both of which you define. For example, you can use tags to categorize Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent set of tag keys to make it easier to search and filter the resources in your account. For best practices, see Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to 256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If you specify more than one tag, separate them by commas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_athena/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [TagResourceErrorBody](amazon_athena/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_athena/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_session(x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TerminateSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Terminates an active session. A TerminateSession call on a session that is already inactive (for example, in a FAILED, TERMINATED or TERMINATING state) succeeds but has no effect. Calculations running in the session when TerminateSession is called are forcefully stopped, but may display as FAILED instead of STOPPED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.terminate_session(
    XAmzTargetAmazonAthenaOperationsApi.AMAZON_ATHENA_TERMINATE_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.terminate_session(
    XAmzTargetAmazonAthenaOperationsApi.AMAZON_ATHENA_TERMINATE_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaOperationsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [TerminateSessionErrorBody](amazon_athena/errors/terminate_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TerminateSessionErrorBody](amazon_athena/errors/terminate_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from an Athena resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_athena/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_athena/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_athena/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PreparedStatements

> Source: [PreparedStatements](amazon_athena/apis/prepared_statements.py)

<details>
<summary><code>def batch_get_prepared_statement(x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetPreparedStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed in UnprocessedPreparedStatementNames.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.batch_get_prepared_statement(
    XAmzTargetAmazonAthenaPreparedStatementsApi.AMAZON_ATHENA_BATCH_GET_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetPreparedStatementErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.batch_get_prepared_statement(
    XAmzTargetAmazonAthenaPreparedStatementsApi.AMAZON_ATHENA_BATCH_GET_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetPreparedStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaPreparedStatementsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_prepared_statements_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [BatchGetPreparedStatementErrorBody](amazon_athena/errors/batch_get_prepared_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetPreparedStatementErrorBody](amazon_athena/errors/batch_get_prepared_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_prepared_statement(x_amz_target: XAmzTargetCreatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePreparedStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a prepared statement for use with SQL queries in Athena.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.create_prepared_statement(
    XAmzTargetCreatePreparedStatement.AMAZON_ATHENA_CREATE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePreparedStatementErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.create_prepared_statement(
    XAmzTargetCreatePreparedStatement.AMAZON_ATHENA_CREATE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePreparedStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePreparedStatementOrStr](amazon_athena/models/enums/x_amz_target_create_prepared_statement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreatePreparedStatementErrorBody](amazon_athena/errors/create_prepared_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePreparedStatementErrorBody](amazon_athena/errors/create_prepared_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_prepared_statement(x_amz_target: XAmzTargetDeletePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePreparedStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the prepared statement with the specified name from the specified workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.delete_prepared_statement(
    XAmzTargetDeletePreparedStatement.AMAZON_ATHENA_DELETE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePreparedStatementErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.delete_prepared_statement(
    XAmzTargetDeletePreparedStatement.AMAZON_ATHENA_DELETE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePreparedStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePreparedStatementOrStr](amazon_athena/models/enums/x_amz_target_delete_prepared_statement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeletePreparedStatementErrorBody](amazon_athena/errors/delete_prepared_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePreparedStatementErrorBody](amazon_athena/errors/delete_prepared_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_prepared_statement(x_amz_target: XAmzTargetGetPreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPreparedStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the prepared statement with the specified name from the specified workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.get_prepared_statement(
    XAmzTargetGetPreparedStatement.AMAZON_ATHENA_GET_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPreparedStatementErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.get_prepared_statement(
    XAmzTargetGetPreparedStatement.AMAZON_ATHENA_GET_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPreparedStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPreparedStatementOrStr](amazon_athena/models/enums/x_amz_target_get_prepared_statement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetPreparedStatementErrorBody](amazon_athena/errors/get_prepared_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPreparedStatementErrorBody](amazon_athena/errors/get_prepared_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_prepared_statements(x_amz_target: XAmzTargetListPreparedStatementsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPreparedStatementsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the prepared statements in the specified workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.list_prepared_statements(
    XAmzTargetListPreparedStatements.AMAZON_ATHENA_LIST_PREPARED_STATEMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreparedStatementsErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.list_prepared_statements(
    XAmzTargetListPreparedStatements.AMAZON_ATHENA_LIST_PREPARED_STATEMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreparedStatementsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPreparedStatementsOrStr](amazon_athena/models/enums/x_amz_target_list_prepared_statements.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListPreparedStatementsErrorBody](amazon_athena/errors/list_prepared_statements_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPreparedStatementsErrorBody](amazon_athena/errors/list_prepared_statements_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_prepared_statement(x_amz_target: XAmzTargetUpdatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePreparedStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a prepared statement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.prepared_statements.with_raw_response.update_prepared_statement(
    XAmzTargetUpdatePreparedStatement.AMAZON_ATHENA_UPDATE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePreparedStatementErrorBody
```

**Async**

```python
result = await async_client.prepared_statements.with_raw_response.update_prepared_statement(
    XAmzTargetUpdatePreparedStatement.AMAZON_ATHENA_UPDATE_PREPARED_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePreparedStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePreparedStatementOrStr](amazon_athena/models/enums/x_amz_target_update_prepared_statement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdatePreparedStatementErrorBody](amazon_athena/errors/update_prepared_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePreparedStatementErrorBody](amazon_athena/errors/update_prepared_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QueryExecutions

> Source: [QueryExecutions](amazon_athena/apis/query_executions.py)

<details>
<summary><code>def batch_get_query_execution(x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetQueryExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of a single query execution or a list of up to 50 query executions, which you provide as an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran. To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.batch_get_query_execution(
    XAmzTargetAmazonAthenaQueryExecutionsApi.AMAZON_ATHENA_BATCH_GET_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetQueryExecutionErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.batch_get_query_execution(
    XAmzTargetAmazonAthenaQueryExecutionsApi.AMAZON_ATHENA_BATCH_GET_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetQueryExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaQueryExecutionsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_query_executions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [BatchGetQueryExecutionErrorBody](amazon_athena/errors/batch_get_query_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetQueryExecutionErrorBody](amazon_athena/errors/batch_get_query_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_execution(x_amz_target: XAmzTargetGetQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a single execution of a query if you have access to the workgroup in which the query ran. Each time a query executes, information about the query execution is saved with a unique ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.get_query_execution(
    XAmzTargetGetQueryExecution.AMAZON_ATHENA_GET_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryExecutionErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.get_query_execution(
    XAmzTargetGetQueryExecution.AMAZON_ATHENA_GET_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryExecutionOrStr](amazon_athena/models/enums/x_amz_target_get_query_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetQueryExecutionErrorBody](amazon_athena/errors/get_query_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryExecutionErrorBody](amazon_athena/errors/get_query_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_results2(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryResults2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Streams the results of a single query execution specified by QueryExecutionId from the Athena query results location in Amazon S3. For more information, see Working with query results, recent queries, and output files in the Amazon Athena User Guide. This request does not execute the query but returns results. Use StartQueryExecution to run a query. To stream query results successfully, the IAM principal with permission to call GetQueryResults also must have permissions to the Amazon S3 GetObject action for the Athena query results location. IAM principals with permission to the Amazon S3 GetObject action for the query results location are able to retrieve query results from Amazon S3 even if permission to the GetQueryResults action is denied. To restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.get_query_results2(
    XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResults2ErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.get_query_results2(
    XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResults2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryResultsOrStr](amazon_athena/models/enums/x_amz_target_get_query_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetQueryResults2ErrorBody](amazon_athena/errors/get_query_results2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryResults2ErrorBody](amazon_athena/errors/get_query_results2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_runtime_statistics2(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryRuntimeStatistics2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns query execution runtime statistics related to a single execution of a query if you have access to the workgroup in which the query ran. Statistics from the Timeline section of the response object are available as soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in the response (like stage-level input and output row count and data size) are updated asynchronously and may not be available immediately after a query completes or, in some cases, may not be returned. The non-timeline statistics are also not included when a query has row-level filters defined in Lake Formation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.get_query_runtime_statistics2(
    XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryRuntimeStatistics2ErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.get_query_runtime_statistics2(
    XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryRuntimeStatistics2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryRuntimeStatisticsOrStr](amazon_athena/models/enums/x_amz_target_get_query_runtime_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetQueryRuntimeStatistics2ErrorBody](amazon_athena/errors/get_query_runtime_statistics2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryRuntimeStatistics2ErrorBody](amazon_athena/errors/get_query_runtime_statistics2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_query_executions(x_amz_target: XAmzTargetListQueryExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListQueryExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the primary workgroup. Requires you to have access to the workgroup in which the queries ran.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.list_query_executions(
    XAmzTargetListQueryExecutions.AMAZON_ATHENA_LIST_QUERY_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQueryExecutionsErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.list_query_executions(
    XAmzTargetListQueryExecutions.AMAZON_ATHENA_LIST_QUERY_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQueryExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListQueryExecutionsOrStr](amazon_athena/models/enums/x_amz_target_list_query_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListQueryExecutionsErrorBody](amazon_athena/errors/list_query_executions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListQueryExecutionsErrorBody](amazon_athena/errors/list_query_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query_execution(x_amz_target: XAmzTargetStartQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartQueryExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs the SQL query statements contained in the Query. Requires you to have access to the workgroup in which the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog. For code samples using the Amazon Web Services SDK for Java, see Examples and Code Samples in the Amazon Athena User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.start_query_execution(
    XAmzTargetStartQueryExecution.AMAZON_ATHENA_START_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryExecutionErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.start_query_execution(
    XAmzTargetStartQueryExecution.AMAZON_ATHENA_START_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartQueryExecutionOrStr](amazon_athena/models/enums/x_amz_target_start_query_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [StartQueryExecutionErrorBody](amazon_athena/errors/start_query_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartQueryExecutionErrorBody](amazon_athena/errors/start_query_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_query_execution(x_amz_target: XAmzTargetStopQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopQueryExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a query execution. Requires you to have access to the workgroup in which the query ran.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_executions.with_raw_response.stop_query_execution(
    XAmzTargetStopQueryExecution.AMAZON_ATHENA_STOP_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryExecutionErrorBody
```

**Async**

```python
result = await async_client.query_executions.with_raw_response.stop_query_execution(
    XAmzTargetStopQueryExecution.AMAZON_ATHENA_STOP_QUERY_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopQueryExecutionOrStr](amazon_athena/models/enums/x_amz_target_stop_query_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [StopQueryExecutionErrorBody](amazon_athena/errors/stop_query_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopQueryExecutionErrorBody](amazon_athena/errors/stop_query_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Session

> Source: [Session](amazon_athena/apis/session.py)

<details>
<summary><code>def get_session(x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the full details of a previously created session, including the session status and configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.get_session(XAmzTargetAmazonAthenaSessionApi.AMAZON_ATHENA_GET_SESSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.get_session(
    XAmzTargetAmazonAthenaSessionApi.AMAZON_ATHENA_GET_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaSessionApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_session_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetSessionErrorBody](amazon_athena/errors/get_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSessionErrorBody](amazon_athena/errors/get_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions(x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the sessions in a workgroup that are in an active state like CREATING, CREATED, IDLE, or BUSY. Newer sessions are listed first; older sessions are listed later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.list_sessions(XAmzTargetListSessions.AMAZON_ATHENA_LIST_SESSIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSessionsErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.list_sessions(XAmzTargetListSessions.AMAZON_ATHENA_LIST_SESSIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSessionsOrStr](amazon_athena/models/enums/x_amz_target_list_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListSessionsErrorBody](amazon_athena/errors/list_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSessionsErrorBody](amazon_athena/errors/list_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_session(x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a session for running calculations within a workgroup. The session is ready when it reaches an IDLE state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.start_session(XAmzTargetStartSession.AMAZON_ATHENA_START_SESSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSessionErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.start_session(XAmzTargetStartSession.AMAZON_ATHENA_START_SESSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartSessionOrStr](amazon_athena/models/enums/x_amz_target_start_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [StartSessionErrorBody](amazon_athena/errors/start_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartSessionErrorBody](amazon_athena/errors/start_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SystemTableConfiguration

> Source: [SystemTableConfiguration](amazon_athena/apis/system_table_configuration.py)

<details>
<summary><code>def create_system_table_configuration(x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSystemTableConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables system tables for the current account. System tables are enabled or disabled for the entire account: creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration to update it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system_table_configuration.with_raw_response.create_system_table_configuration(
    XAmzTargetAmazonAthenaSystemTableConfigurationApi.AMAZON_ATHENA_CREATE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSystemTableConfigurationErrorBody
```

**Async**

```python
result = await async_client.system_table_configuration.with_raw_response.create_system_table_configuration(
    XAmzTargetAmazonAthenaSystemTableConfigurationApi.AMAZON_ATHENA_CREATE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSystemTableConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_system_table_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateSystemTableConfigurationErrorBody](amazon_athena/errors/create_system_table_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSystemTableConfigurationErrorBody](amazon_athena/errors/create_system_table_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_system_table_configuration(x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSystemTableConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables system tables for the current account by deleting the account-level configuration. If the configuration doesn't exist, the operation succeeds without making any changes. The system table and previously published data are left intact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system_table_configuration.with_raw_response.delete_system_table_configuration(
    XAmzTargetDeleteSystemTableConfiguration.AMAZON_ATHENA_DELETE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSystemTableConfigurationErrorBody
```

**Async**

```python
result = await async_client.system_table_configuration.with_raw_response.delete_system_table_configuration(
    XAmzTargetDeleteSystemTableConfiguration.AMAZON_ATHENA_DELETE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSystemTableConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSystemTableConfigurationOrStr](amazon_athena/models/enums/x_amz_target_delete_system_table_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteSystemTableConfigurationErrorBody](amazon_athena/errors/delete_system_table_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSystemTableConfigurationErrorBody](amazon_athena/errors/delete_system_table_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_system_table_configuration(x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSystemTableConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the account-level system tables configuration. Fails with a ResourceNotFoundException if system tables are not enabled for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system_table_configuration.with_raw_response.get_system_table_configuration(
    XAmzTargetGetSystemTableConfiguration.AMAZON_ATHENA_GET_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSystemTableConfigurationErrorBody
```

**Async**

```python
result = await async_client.system_table_configuration.with_raw_response.get_system_table_configuration(
    XAmzTargetGetSystemTableConfiguration.AMAZON_ATHENA_GET_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSystemTableConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSystemTableConfigurationOrStr](amazon_athena/models/enums/x_amz_target_get_system_table_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetSystemTableConfigurationErrorBody](amazon_athena/errors/get_system_table_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSystemTableConfigurationErrorBody](amazon_athena/errors/get_system_table_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_system_table_configuration(x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSystemTableConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the account-level system tables configuration. If no configuration exists, use CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system_table_configuration.with_raw_response.update_system_table_configuration(
    XAmzTargetUpdateSystemTableConfiguration.AMAZON_ATHENA_UPDATE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSystemTableConfigurationErrorBody
```

**Async**

```python
result = await async_client.system_table_configuration.with_raw_response.update_system_table_configuration(
    XAmzTargetUpdateSystemTableConfiguration.AMAZON_ATHENA_UPDATE_SYSTEM_TABLE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSystemTableConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSystemTableConfigurationOrStr](amazon_athena/models/enums/x_amz_target_update_system_table_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateSystemTableConfigurationErrorBody](amazon_athena/errors/update_system_table_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSystemTableConfigurationErrorBody](amazon_athena/errors/update_system_table_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TableMetadataApi

> Source: [TableMetadataApi](amazon_athena/apis/table_metadata_api.py)

<details>
<summary><code>def get_table_metadata(x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTableMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns table metadata for the specified catalog, database, and table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.table_metadata_api.with_raw_response.get_table_metadata(
    XAmzTargetAmazonAthenaTableMetadataApi.AMAZON_ATHENA_GET_TABLE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableMetadataErrorBody
```

**Async**

```python
result = await async_client.table_metadata_api.with_raw_response.get_table_metadata(
    XAmzTargetAmazonAthenaTableMetadataApi.AMAZON_ATHENA_GET_TABLE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaTableMetadataApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_table_metadata_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetTableMetadataErrorBody](amazon_athena/errors/get_table_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTableMetadataErrorBody](amazon_athena/errors/get_table_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_table_metadata(x_amz_target: XAmzTargetListTableMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTableMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the metadata for the tables in the specified data catalog database.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.table_metadata_api.with_raw_response.list_table_metadata(
    XAmzTargetListTableMetadata.AMAZON_ATHENA_LIST_TABLE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTableMetadataErrorBody
```

**Async**

```python
result = await async_client.table_metadata_api.with_raw_response.list_table_metadata(
    XAmzTargetListTableMetadata.AMAZON_ATHENA_LIST_TABLE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTableMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTableMetadataOrStr](amazon_athena/models/enums/x_amz_target_list_table_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListTableMetadataErrorBody](amazon_athena/errors/list_table_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTableMetadataErrorBody](amazon_athena/errors/list_table_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_athena/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAmazonAthenaTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags associated with an Athena resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAmazonAthenaTagsApi.AMAZON_ATHENA_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAmazonAthenaTagsApi.AMAZON_ATHENA_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaTagsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_athena/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_athena/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag consists of a key and an optional value, both of which you define. For example, you can use tags to categorize Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent set of tag keys to make it easier to search and filter the resources in your account. For best practices, see Tagging Best Practices. Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to 256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following characters: + - = . _ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If you specify more than one tag, separate them by commas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource2(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource2(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_athena/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [TagResource2ErrorBody](amazon_athena/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_athena/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from an Athena resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource2(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource2(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_athena/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UntagResource2ErrorBody](amazon_athena/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_athena/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WorkGroups

> Source: [WorkGroups](amazon_athena/apis/work_groups.py)

<details>
<summary><code>def create_work_group(x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateWorkGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an Athena SQL workgroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.work_groups.with_raw_response.create_work_group(
    XAmzTargetAmazonAthenaWorkGroupsApi.AMAZON_ATHENA_CREATE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkGroupErrorBody
```

**Async**

```python
result = await async_client.work_groups.with_raw_response.create_work_group(
    XAmzTargetAmazonAthenaWorkGroupsApi.AMAZON_ATHENA_CREATE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonAthenaWorkGroupsApiOrStr](amazon_athena/models/enums/x_amz_target_amazon_athena_work_groups_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [CreateWorkGroupErrorBody](amazon_athena/errors/create_work_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateWorkGroupErrorBody](amazon_athena/errors/create_work_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_work_group(x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteWorkGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.work_groups.with_raw_response.delete_work_group(
    XAmzTargetDeleteWorkGroup.AMAZON_ATHENA_DELETE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkGroupErrorBody
```

**Async**

```python
result = await async_client.work_groups.with_raw_response.delete_work_group(
    XAmzTargetDeleteWorkGroup.AMAZON_ATHENA_DELETE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteWorkGroupOrStr](amazon_athena/models/enums/x_amz_target_delete_work_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [DeleteWorkGroupErrorBody](amazon_athena/errors/delete_work_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteWorkGroupErrorBody](amazon_athena/errors/delete_work_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_work_group(x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetWorkGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the workgroup with the specified name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.work_groups.with_raw_response.get_work_group(XAmzTargetGetWorkGroup.AMAZON_ATHENA_GET_WORK_GROUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkGroupErrorBody
```

**Async**

```python
result = await async_client.work_groups.with_raw_response.get_work_group(
    XAmzTargetGetWorkGroup.AMAZON_ATHENA_GET_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetWorkGroupOrStr](amazon_athena/models/enums/x_amz_target_get_work_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [GetWorkGroupErrorBody](amazon_athena/errors/get_work_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetWorkGroupErrorBody](amazon_athena/errors/get_work_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_work_groups(x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListWorkGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists available workgroups for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.work_groups.with_raw_response.list_work_groups(XAmzTargetListWorkGroups.AMAZON_ATHENA_LIST_WORK_GROUPS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkGroupsErrorBody
```

**Async**

```python
result = await async_client.work_groups.with_raw_response.list_work_groups(
    XAmzTargetListWorkGroups.AMAZON_ATHENA_LIST_WORK_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWorkGroupsOrStr](amazon_athena/models/enums/x_amz_target_list_work_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [ListWorkGroupsErrorBody](amazon_athena/errors/list_work_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListWorkGroupsErrorBody](amazon_athena/errors/list_work_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_work_group(x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateWorkGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only ConfigurationUpdates can be specified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.work_groups.with_raw_response.update_work_group(
    XAmzTargetUpdateWorkGroup.AMAZON_ATHENA_UPDATE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkGroupErrorBody
```

**Async**

```python
result = await async_client.work_groups.with_raw_response.update_work_group(
    XAmzTargetUpdateWorkGroup.AMAZON_ATHENA_UPDATE_WORK_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateWorkGroupOrStr](amazon_athena/models/enums/x_amz_target_update_work_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_athena/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_athena/core/results.py)&#91;None, [UpdateWorkGroupErrorBody](amazon_athena/errors/update_work_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateWorkGroupErrorBody](amazon_athena/errors/update_work_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_athena/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_athena/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

