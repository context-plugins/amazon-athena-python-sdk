# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonAthenaClient](amazon_athena/client.py)

## CalculationExecution

> Source: [CalculationExecution](amazon_athena/apis/calculation_execution.py)

<details>
<summary><code>def get_calculation_execution(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.calculation_execution.get_calculation_execution(XAmzTarget.AMAZON_ATHENA_GET_CALCULATION_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionErrorBody
```

**Async**

```python
try:
    await async_client.calculation_execution.get_calculation_execution(
        XAmzTarget.AMAZON_ATHENA_GET_CALCULATION_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetCalculationExecutionErrorBody](amazon_athena/errors/get_calculation_execution_error.py)&#93;</code>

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
<summary><code>def list_calculation_executions(x_amz_target: XAmzTargetListCalculationExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.calculation_execution.list_calculation_executions(
        XAmzTargetListCalculationExecutions.AMAZON_ATHENA_LIST_CALCULATION_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCalculationExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.calculation_execution.list_calculation_executions(
        XAmzTargetListCalculationExecutions.AMAZON_ATHENA_LIST_CALCULATION_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCalculationExecutionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListCalculationExecutionsErrorBody](amazon_athena/errors/list_calculation_executions_error.py)&#93;</code>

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
<summary><code>def start_calculation_execution(x_amz_target: XAmzTargetStartCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.calculation_execution.start_calculation_execution(
        XAmzTargetStartCalculationExecution.AMAZON_ATHENA_START_CALCULATION_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCalculationExecutionErrorBody
```

**Async**

```python
try:
    await async_client.calculation_execution.start_calculation_execution(
        XAmzTargetStartCalculationExecution.AMAZON_ATHENA_START_CALCULATION_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCalculationExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[StartCalculationExecutionErrorBody](amazon_athena/errors/start_calculation_execution_error.py)&#93;</code>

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
<summary><code>def stop_calculation_execution(x_amz_target: XAmzTargetStopCalculationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.calculation_execution.stop_calculation_execution(
        XAmzTargetStopCalculationExecution.AMAZON_ATHENA_STOP_CALCULATION_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCalculationExecutionErrorBody
```

**Async**

```python
try:
    await async_client.calculation_execution.stop_calculation_execution(
        XAmzTargetStopCalculationExecution.AMAZON_ATHENA_STOP_CALCULATION_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCalculationExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[StopCalculationExecutionErrorBody](amazon_athena/errors/stop_calculation_execution_error.py)&#93;</code>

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
<summary><code>def cancel_capacity_reservation(x_amz_target: XAmzTargetAmazonAthenaCapacityReservationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.cancel_capacity_reservation(
        XAmzTargetAmazonAthenaCapacityReservationApi.AMAZON_ATHENA_CANCEL_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelCapacityReservationErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.cancel_capacity_reservation(
        XAmzTargetAmazonAthenaCapacityReservationApi.AMAZON_ATHENA_CANCEL_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelCapacityReservationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CancelCapacityReservationErrorBody](amazon_athena/errors/cancel_capacity_reservation_error.py)&#93;</code>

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
<summary><code>def create_capacity_reservation(x_amz_target: XAmzTargetCreateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.create_capacity_reservation(
        XAmzTargetCreateCapacityReservation.AMAZON_ATHENA_CREATE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCapacityReservationErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.create_capacity_reservation(
        XAmzTargetCreateCapacityReservation.AMAZON_ATHENA_CREATE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCapacityReservationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateCapacityReservationErrorBody](amazon_athena/errors/create_capacity_reservation_error.py)&#93;</code>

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
<summary><code>def delete_capacity_reservation(x_amz_target: XAmzTargetDeleteCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.delete_capacity_reservation(
        XAmzTargetDeleteCapacityReservation.AMAZON_ATHENA_DELETE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCapacityReservationErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.delete_capacity_reservation(
        XAmzTargetDeleteCapacityReservation.AMAZON_ATHENA_DELETE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCapacityReservationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteCapacityReservationErrorBody](amazon_athena/errors/delete_capacity_reservation_error.py)&#93;</code>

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
<summary><code>def get_capacity_reservation(x_amz_target: XAmzTargetGetCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.get_capacity_reservation(
        XAmzTargetGetCapacityReservation.AMAZON_ATHENA_GET_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapacityReservationErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.get_capacity_reservation(
        XAmzTargetGetCapacityReservation.AMAZON_ATHENA_GET_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapacityReservationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetCapacityReservationErrorBody](amazon_athena/errors/get_capacity_reservation_error.py)&#93;</code>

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
<summary><code>def list_capacity_reservations(x_amz_target: XAmzTargetListCapacityReservationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.list_capacity_reservations(
        XAmzTargetListCapacityReservations.AMAZON_ATHENA_LIST_CAPACITY_RESERVATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCapacityReservationsErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.list_capacity_reservations(
        XAmzTargetListCapacityReservations.AMAZON_ATHENA_LIST_CAPACITY_RESERVATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCapacityReservationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListCapacityReservationsErrorBody](amazon_athena/errors/list_capacity_reservations_error.py)&#93;</code>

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
<summary><code>def update_capacity_reservation(x_amz_target: XAmzTargetUpdateCapacityReservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capacity_reservation_api.update_capacity_reservation(
        XAmzTargetUpdateCapacityReservation.AMAZON_ATHENA_UPDATE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCapacityReservationErrorBody
```

**Async**

```python
try:
    await async_client.capacity_reservation_api.update_capacity_reservation(
        XAmzTargetUpdateCapacityReservation.AMAZON_ATHENA_UPDATE_CAPACITY_RESERVATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCapacityReservationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateCapacityReservationErrorBody](amazon_athena/errors/update_capacity_reservation_error.py)&#93;</code>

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
<summary><code>def create_data_catalog(x_amz_target: XAmzTargetAmazonAthenaDataCatalogsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_catalogs.create_data_catalog(XAmzTargetAmazonAthenaDataCatalogsApi.AMAZON_ATHENA_CREATE_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataCatalogErrorBody
```

**Async**

```python
try:
    await async_client.data_catalogs.create_data_catalog(
        XAmzTargetAmazonAthenaDataCatalogsApi.AMAZON_ATHENA_CREATE_DATA_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataCatalogErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateDataCatalogErrorBody](amazon_athena/errors/create_data_catalog_error.py)&#93;</code>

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
<summary><code>def delete_data_catalog(x_amz_target: XAmzTargetDeleteDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_catalogs.delete_data_catalog(XAmzTargetDeleteDataCatalog.AMAZON_ATHENA_DELETE_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataCatalogErrorBody
```

**Async**

```python
try:
    await async_client.data_catalogs.delete_data_catalog(XAmzTargetDeleteDataCatalog.AMAZON_ATHENA_DELETE_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataCatalogErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteDataCatalogErrorBody](amazon_athena/errors/delete_data_catalog_error.py)&#93;</code>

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
<summary><code>def get_data_catalog(x_amz_target: XAmzTargetGetDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_catalogs.get_data_catalog(XAmzTargetGetDataCatalog.AMAZON_ATHENA_GET_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataCatalogErrorBody
```

**Async**

```python
try:
    await async_client.data_catalogs.get_data_catalog(XAmzTargetGetDataCatalog.AMAZON_ATHENA_GET_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataCatalogErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetDataCatalogErrorBody](amazon_athena/errors/get_data_catalog_error.py)&#93;</code>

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
<summary><code>def list_data_catalogs(x_amz_target: XAmzTargetListDataCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_catalogs.list_data_catalogs(XAmzTargetListDataCatalogs.AMAZON_ATHENA_LIST_DATA_CATALOGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataCatalogsErrorBody
```

**Async**

```python
try:
    await async_client.data_catalogs.list_data_catalogs(XAmzTargetListDataCatalogs.AMAZON_ATHENA_LIST_DATA_CATALOGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataCatalogsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListDataCatalogsErrorBody](amazon_athena/errors/list_data_catalogs_error.py)&#93;</code>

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
<summary><code>def update_data_catalog(x_amz_target: XAmzTargetUpdateDataCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_catalogs.update_data_catalog(XAmzTargetUpdateDataCatalog.AMAZON_ATHENA_UPDATE_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDataCatalogErrorBody
```

**Async**

```python
try:
    await async_client.data_catalogs.update_data_catalog(XAmzTargetUpdateDataCatalog.AMAZON_ATHENA_UPDATE_DATA_CATALOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDataCatalogErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateDataCatalogErrorBody](amazon_athena/errors/update_data_catalog_error.py)&#93;</code>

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
<summary><code>def get_database(x_amz_target: XAmzTargetAmazonAthenaDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.databases.get_database(XAmzTargetAmazonAthenaDatabasesApi.AMAZON_ATHENA_GET_DATABASE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.databases.get_database(XAmzTargetAmazonAthenaDatabasesApi.AMAZON_ATHENA_GET_DATABASE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetDatabaseErrorBody](amazon_athena/errors/get_database_error.py)&#93;</code>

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
<summary><code>def list_databases(x_amz_target: XAmzTargetListDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.databases.list_databases(XAmzTargetListDatabases.AMAZON_ATHENA_LIST_DATABASES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatabasesErrorBody
```

**Async**

```python
try:
    await async_client.databases.list_databases(XAmzTargetListDatabases.AMAZON_ATHENA_LIST_DATABASES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatabasesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListDatabasesErrorBody](amazon_athena/errors/list_databases_error.py)&#93;</code>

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
<summary><code>def batch_get_named_query(x_amz_target: XAmzTargetAmazonAthenaNamedQueriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.batch_get_named_query(
        XAmzTargetAmazonAthenaNamedQueriesApi.AMAZON_ATHENA_BATCH_GET_NAMED_QUERY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetNamedQueryErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.batch_get_named_query(
        XAmzTargetAmazonAthenaNamedQueriesApi.AMAZON_ATHENA_BATCH_GET_NAMED_QUERY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetNamedQueryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[BatchGetNamedQueryErrorBody](amazon_athena/errors/batch_get_named_query_error.py)&#93;</code>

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
<summary><code>def create_named_query(x_amz_target: XAmzTargetCreateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.create_named_query(XAmzTargetCreateNamedQuery.AMAZON_ATHENA_CREATE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNamedQueryErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.create_named_query(XAmzTargetCreateNamedQuery.AMAZON_ATHENA_CREATE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNamedQueryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateNamedQueryErrorBody](amazon_athena/errors/create_named_query_error.py)&#93;</code>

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
<summary><code>def delete_named_query(x_amz_target: XAmzTargetDeleteNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.delete_named_query(XAmzTargetDeleteNamedQuery.AMAZON_ATHENA_DELETE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNamedQueryErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.delete_named_query(XAmzTargetDeleteNamedQuery.AMAZON_ATHENA_DELETE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNamedQueryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteNamedQueryErrorBody](amazon_athena/errors/delete_named_query_error.py)&#93;</code>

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
<summary><code>def get_named_query(x_amz_target: XAmzTargetGetNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.get_named_query(XAmzTargetGetNamedQuery.AMAZON_ATHENA_GET_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNamedQueryErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.get_named_query(XAmzTargetGetNamedQuery.AMAZON_ATHENA_GET_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNamedQueryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetNamedQueryErrorBody](amazon_athena/errors/get_named_query_error.py)&#93;</code>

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
<summary><code>def list_named_queries(x_amz_target: XAmzTargetListNamedQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.list_named_queries(XAmzTargetListNamedQueries.AMAZON_ATHENA_LIST_NAMED_QUERIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNamedQueriesErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.list_named_queries(XAmzTargetListNamedQueries.AMAZON_ATHENA_LIST_NAMED_QUERIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNamedQueriesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListNamedQueriesErrorBody](amazon_athena/errors/list_named_queries_error.py)&#93;</code>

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
<summary><code>def update_named_query(x_amz_target: XAmzTargetUpdateNamedQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.named_queries.update_named_query(XAmzTargetUpdateNamedQuery.AMAZON_ATHENA_UPDATE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNamedQueryErrorBody
```

**Async**

```python
try:
    await async_client.named_queries.update_named_query(XAmzTargetUpdateNamedQuery.AMAZON_ATHENA_UPDATE_NAMED_QUERY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNamedQueryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateNamedQueryErrorBody](amazon_athena/errors/update_named_query_error.py)&#93;</code>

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
<summary><code>def create_notebook(x_amz_target: XAmzTargetAmazonAthenaNotebookApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook.create_notebook(XAmzTargetAmazonAthenaNotebookApi.AMAZON_ATHENA_CREATE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNotebookErrorBody
```

**Async**

```python
try:
    await async_client.notebook.create_notebook(XAmzTargetAmazonAthenaNotebookApi.AMAZON_ATHENA_CREATE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNotebookErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateNotebookErrorBody](amazon_athena/errors/create_notebook_error.py)&#93;</code>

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
<summary><code>def delete_notebook(x_amz_target: XAmzTargetDeleteNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook.delete_notebook(XAmzTargetDeleteNotebook.AMAZON_ATHENA_DELETE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNotebookErrorBody
```

**Async**

```python
try:
    await async_client.notebook.delete_notebook(XAmzTargetDeleteNotebook.AMAZON_ATHENA_DELETE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNotebookErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteNotebookErrorBody](amazon_athena/errors/delete_notebook_error.py)&#93;</code>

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
<summary><code>def export_notebook(x_amz_target: XAmzTargetExportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook.export_notebook(XAmzTargetExportNotebook.AMAZON_ATHENA_EXPORT_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExportNotebookErrorBody
```

**Async**

```python
try:
    await async_client.notebook.export_notebook(XAmzTargetExportNotebook.AMAZON_ATHENA_EXPORT_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExportNotebookErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ExportNotebookErrorBody](amazon_athena/errors/export_notebook_error.py)&#93;</code>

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
<summary><code>def import_notebook(x_amz_target: XAmzTargetImportNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook.import_notebook(XAmzTargetImportNotebook.AMAZON_ATHENA_IMPORT_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportNotebookErrorBody
```

**Async**

```python
try:
    await async_client.notebook.import_notebook(XAmzTargetImportNotebook.AMAZON_ATHENA_IMPORT_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportNotebookErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ImportNotebookErrorBody](amazon_athena/errors/import_notebook_error.py)&#93;</code>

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
<summary><code>def update_notebook(x_amz_target: XAmzTargetUpdateNotebookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook.update_notebook(XAmzTargetUpdateNotebook.AMAZON_ATHENA_UPDATE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNotebookErrorBody
```

**Async**

```python
try:
    await async_client.notebook.update_notebook(XAmzTargetUpdateNotebook.AMAZON_ATHENA_UPDATE_NOTEBOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNotebookErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateNotebookErrorBody](amazon_athena/errors/update_notebook_error.py)&#93;</code>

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
<summary><code>def get_notebook_metadata(x_amz_target: XAmzTargetAmazonAthenaNotebookMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook_metadata_api.get_notebook_metadata(
        XAmzTargetAmazonAthenaNotebookMetadataApi.AMAZON_ATHENA_GET_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNotebookMetadataErrorBody
```

**Async**

```python
try:
    await async_client.notebook_metadata_api.get_notebook_metadata(
        XAmzTargetAmazonAthenaNotebookMetadataApi.AMAZON_ATHENA_GET_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNotebookMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetNotebookMetadataErrorBody](amazon_athena/errors/get_notebook_metadata_error.py)&#93;</code>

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
<summary><code>def list_notebook_metadata(x_amz_target: XAmzTargetListNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook_metadata_api.list_notebook_metadata(
        XAmzTargetListNotebookMetadata.AMAZON_ATHENA_LIST_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookMetadataErrorBody
```

**Async**

```python
try:
    await async_client.notebook_metadata_api.list_notebook_metadata(
        XAmzTargetListNotebookMetadata.AMAZON_ATHENA_LIST_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListNotebookMetadataErrorBody](amazon_athena/errors/list_notebook_metadata_error.py)&#93;</code>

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
<summary><code>def update_notebook_metadata(x_amz_target: XAmzTargetUpdateNotebookMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.notebook_metadata_api.update_notebook_metadata(
        XAmzTargetUpdateNotebookMetadata.AMAZON_ATHENA_UPDATE_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNotebookMetadataErrorBody
```

**Async**

```python
try:
    await async_client.notebook_metadata_api.update_notebook_metadata(
        XAmzTargetUpdateNotebookMetadata.AMAZON_ATHENA_UPDATE_NOTEBOOK_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNotebookMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateNotebookMetadataErrorBody](amazon_athena/errors/update_notebook_metadata_error.py)&#93;</code>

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
<summary><code>def create_presigned_notebook_url(x_amz_target: XAmzTargetCreatePresignedNotebookUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.create_presigned_notebook_url(
        XAmzTargetCreatePresignedNotebookUrl.AMAZON_ATHENA_CREATE_PRESIGNED_NOTEBOOK_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePresignedNotebookUrlErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_presigned_notebook_url(
        XAmzTargetCreatePresignedNotebookUrl.AMAZON_ATHENA_CREATE_PRESIGNED_NOTEBOOK_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePresignedNotebookUrlErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreatePresignedNotebookUrlErrorBody](amazon_athena/errors/create_presigned_notebook_url_error.py)&#93;</code>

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
<summary><code>def get_calculation_execution_code(x_amz_target: XAmzTargetGetCalculationExecutionCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_calculation_execution_code(
        XAmzTargetGetCalculationExecutionCode.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_CODE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionCodeErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_calculation_execution_code(
        XAmzTargetGetCalculationExecutionCode.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_CODE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionCodeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetCalculationExecutionCodeErrorBody](amazon_athena/errors/get_calculation_execution_code_error.py)&#93;</code>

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
<summary><code>def get_calculation_execution_status(x_amz_target: XAmzTargetGetCalculationExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_calculation_execution_status(
        XAmzTargetGetCalculationExecutionStatus.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionStatusErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_calculation_execution_status(
        XAmzTargetGetCalculationExecutionStatus.AMAZON_ATHENA_GET_CALCULATION_EXECUTION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCalculationExecutionStatusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetCalculationExecutionStatusErrorBody](amazon_athena/errors/get_calculation_execution_status_error.py)&#93;</code>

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
<summary><code>def get_capacity_assignment_configuration(x_amz_target: XAmzTargetGetCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_capacity_assignment_configuration(
        XAmzTargetGetCapacityAssignmentConfiguration.AMAZON_ATHENA_GET_CAPACITY_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapacityAssignmentConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_capacity_assignment_configuration(
        XAmzTargetGetCapacityAssignmentConfiguration.AMAZON_ATHENA_GET_CAPACITY_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapacityAssignmentConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/get_capacity_assignment_configuration_error.py)&#93;</code>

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
<summary><code>def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_query_results(XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryResultsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_query_results(XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryResultsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetQueryResultsErrorBody](amazon_athena/errors/get_query_results_error.py)&#93;</code>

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
<summary><code>def get_query_runtime_statistics(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_query_runtime_statistics(
        XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryRuntimeStatisticsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_query_runtime_statistics(
        XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryRuntimeStatisticsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetQueryRuntimeStatisticsErrorBody](amazon_athena/errors/get_query_runtime_statistics_error.py)&#93;</code>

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
<summary><code>def get_resource_dashboard(x_amz_target: XAmzTargetGetResourceDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_resource_dashboard(XAmzTargetGetResourceDashboard.AMAZON_ATHENA_GET_RESOURCE_DASHBOARD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceDashboardErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_resource_dashboard(
        XAmzTargetGetResourceDashboard.AMAZON_ATHENA_GET_RESOURCE_DASHBOARD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceDashboardErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetResourceDashboardErrorBody](amazon_athena/errors/get_resource_dashboard_error.py)&#93;</code>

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
<summary><code>def get_session_endpoint(x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_session_endpoint(XAmzTargetGetSessionEndpoint.AMAZON_ATHENA_GET_SESSION_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_session_endpoint(XAmzTargetGetSessionEndpoint.AMAZON_ATHENA_GET_SESSION_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetSessionEndpointErrorBody](amazon_athena/errors/get_session_endpoint_error.py)&#93;</code>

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
<summary><code>def get_session_status(x_amz_target: XAmzTargetGetSessionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_session_status(XAmzTargetGetSessionStatus.AMAZON_ATHENA_GET_SESSION_STATUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionStatusErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_session_status(XAmzTargetGetSessionStatus.AMAZON_ATHENA_GET_SESSION_STATUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionStatusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetSessionStatusErrorBody](amazon_athena/errors/get_session_status_error.py)&#93;</code>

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
<summary><code>def list_application_dpu_sizes(x_amz_target: XAmzTargetListApplicationDpuSizesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_application_dpu_sizes(
        XAmzTargetListApplicationDpuSizes.AMAZON_ATHENA_LIST_APPLICATION_DPU_SIZES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationDpuSizesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_application_dpu_sizes(
        XAmzTargetListApplicationDpuSizes.AMAZON_ATHENA_LIST_APPLICATION_DPU_SIZES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationDpuSizesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListApplicationDpuSizesErrorBody](amazon_athena/errors/list_application_dpu_sizes_error.py)&#93;</code>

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
<summary><code>def list_engine_versions(x_amz_target: XAmzTargetListEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_engine_versions(XAmzTargetListEngineVersions.AMAZON_ATHENA_LIST_ENGINE_VERSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEngineVersionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_engine_versions(XAmzTargetListEngineVersions.AMAZON_ATHENA_LIST_ENGINE_VERSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEngineVersionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListEngineVersionsErrorBody](amazon_athena/errors/list_engine_versions_error.py)&#93;</code>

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
<summary><code>def list_executors(x_amz_target: XAmzTargetListExecutorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_executors(XAmzTargetListExecutors.AMAZON_ATHENA_LIST_EXECUTORS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExecutorsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_executors(XAmzTargetListExecutors.AMAZON_ATHENA_LIST_EXECUTORS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExecutorsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListExecutorsErrorBody](amazon_athena/errors/list_executors_error.py)&#93;</code>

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
<summary><code>def list_notebook_sessions(x_amz_target: XAmzTargetListNotebookSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_notebook_sessions(XAmzTargetListNotebookSessions.AMAZON_ATHENA_LIST_NOTEBOOK_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookSessionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_notebook_sessions(
        XAmzTargetListNotebookSessions.AMAZON_ATHENA_LIST_NOTEBOOK_SESSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookSessionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListNotebookSessionsErrorBody](amazon_athena/errors/list_notebook_sessions_error.py)&#93;</code>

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
<summary><code>def list_system_table_statuses(x_amz_target: XAmzTargetListSystemTableStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_system_table_statuses(
        XAmzTargetListSystemTableStatuses.AMAZON_ATHENA_LIST_SYSTEM_TABLE_STATUSES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSystemTableStatusesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_system_table_statuses(
        XAmzTargetListSystemTableStatuses.AMAZON_ATHENA_LIST_SYSTEM_TABLE_STATUSES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSystemTableStatusesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListSystemTableStatusesErrorBody](amazon_athena/errors/list_system_table_statuses_error.py)&#93;</code>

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
<summary><code>def put_capacity_assignment_configuration(x_amz_target: XAmzTargetPutCapacityAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.put_capacity_assignment_configuration(
        XAmzTargetPutCapacityAssignmentConfiguration.AMAZON_ATHENA_PUT_CAPACITY_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCapacityAssignmentConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_capacity_assignment_configuration(
        XAmzTargetPutCapacityAssignmentConfiguration.AMAZON_ATHENA_PUT_CAPACITY_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCapacityAssignmentConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[PutCapacityAssignmentConfigurationErrorBody](amazon_athena/errors/put_capacity_assignment_configuration_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.tag_resource(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_athena/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def terminate_session(x_amz_target: XAmzTargetAmazonAthenaOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.terminate_session(XAmzTargetAmazonAthenaOperationsApi.AMAZON_ATHENA_TERMINATE_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSessionErrorBody
```

**Async**

```python
try:
    await async_client.operations.terminate_session(XAmzTargetAmazonAthenaOperationsApi.AMAZON_ATHENA_TERMINATE_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[TerminateSessionErrorBody](amazon_athena/errors/terminate_session_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.untag_resource(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_athena/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def batch_get_prepared_statement(x_amz_target: XAmzTargetAmazonAthenaPreparedStatementsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.batch_get_prepared_statement(
        XAmzTargetAmazonAthenaPreparedStatementsApi.AMAZON_ATHENA_BATCH_GET_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetPreparedStatementErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.batch_get_prepared_statement(
        XAmzTargetAmazonAthenaPreparedStatementsApi.AMAZON_ATHENA_BATCH_GET_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetPreparedStatementErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[BatchGetPreparedStatementErrorBody](amazon_athena/errors/batch_get_prepared_statement_error.py)&#93;</code>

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
<summary><code>def create_prepared_statement(x_amz_target: XAmzTargetCreatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.create_prepared_statement(
        XAmzTargetCreatePreparedStatement.AMAZON_ATHENA_CREATE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePreparedStatementErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.create_prepared_statement(
        XAmzTargetCreatePreparedStatement.AMAZON_ATHENA_CREATE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePreparedStatementErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreatePreparedStatementErrorBody](amazon_athena/errors/create_prepared_statement_error.py)&#93;</code>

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
<summary><code>def delete_prepared_statement(x_amz_target: XAmzTargetDeletePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.delete_prepared_statement(
        XAmzTargetDeletePreparedStatement.AMAZON_ATHENA_DELETE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePreparedStatementErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.delete_prepared_statement(
        XAmzTargetDeletePreparedStatement.AMAZON_ATHENA_DELETE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePreparedStatementErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeletePreparedStatementErrorBody](amazon_athena/errors/delete_prepared_statement_error.py)&#93;</code>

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
<summary><code>def get_prepared_statement(x_amz_target: XAmzTargetGetPreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.get_prepared_statement(
        XAmzTargetGetPreparedStatement.AMAZON_ATHENA_GET_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPreparedStatementErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.get_prepared_statement(
        XAmzTargetGetPreparedStatement.AMAZON_ATHENA_GET_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPreparedStatementErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetPreparedStatementErrorBody](amazon_athena/errors/get_prepared_statement_error.py)&#93;</code>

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
<summary><code>def list_prepared_statements(x_amz_target: XAmzTargetListPreparedStatementsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.list_prepared_statements(
        XAmzTargetListPreparedStatements.AMAZON_ATHENA_LIST_PREPARED_STATEMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPreparedStatementsErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.list_prepared_statements(
        XAmzTargetListPreparedStatements.AMAZON_ATHENA_LIST_PREPARED_STATEMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPreparedStatementsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListPreparedStatementsErrorBody](amazon_athena/errors/list_prepared_statements_error.py)&#93;</code>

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
<summary><code>def update_prepared_statement(x_amz_target: XAmzTargetUpdatePreparedStatementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.prepared_statements.update_prepared_statement(
        XAmzTargetUpdatePreparedStatement.AMAZON_ATHENA_UPDATE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePreparedStatementErrorBody
```

**Async**

```python
try:
    await async_client.prepared_statements.update_prepared_statement(
        XAmzTargetUpdatePreparedStatement.AMAZON_ATHENA_UPDATE_PREPARED_STATEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePreparedStatementErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdatePreparedStatementErrorBody](amazon_athena/errors/update_prepared_statement_error.py)&#93;</code>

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
<summary><code>def batch_get_query_execution(x_amz_target: XAmzTargetAmazonAthenaQueryExecutionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.batch_get_query_execution(
        XAmzTargetAmazonAthenaQueryExecutionsApi.AMAZON_ATHENA_BATCH_GET_QUERY_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetQueryExecutionErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.batch_get_query_execution(
        XAmzTargetAmazonAthenaQueryExecutionsApi.AMAZON_ATHENA_BATCH_GET_QUERY_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetQueryExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[BatchGetQueryExecutionErrorBody](amazon_athena/errors/batch_get_query_execution_error.py)&#93;</code>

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
<summary><code>def get_query_execution(x_amz_target: XAmzTargetGetQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.get_query_execution(XAmzTargetGetQueryExecution.AMAZON_ATHENA_GET_QUERY_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryExecutionErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.get_query_execution(
        XAmzTargetGetQueryExecution.AMAZON_ATHENA_GET_QUERY_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetQueryExecutionErrorBody](amazon_athena/errors/get_query_execution_error.py)&#93;</code>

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
<summary><code>def get_query_results2(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.get_query_results2(XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryResults2ErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.get_query_results2(XAmzTargetGetQueryResults.AMAZON_ATHENA_GET_QUERY_RESULTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryResults2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetQueryResults2ErrorBody](amazon_athena/errors/get_query_results2_error.py)&#93;</code>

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
<summary><code>def get_query_runtime_statistics2(x_amz_target: XAmzTargetGetQueryRuntimeStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.get_query_runtime_statistics2(
        XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryRuntimeStatistics2ErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.get_query_runtime_statistics2(
        XAmzTargetGetQueryRuntimeStatistics.AMAZON_ATHENA_GET_QUERY_RUNTIME_STATISTICS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueryRuntimeStatistics2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetQueryRuntimeStatistics2ErrorBody](amazon_athena/errors/get_query_runtime_statistics2_error.py)&#93;</code>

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
<summary><code>def list_query_executions(x_amz_target: XAmzTargetListQueryExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.list_query_executions(XAmzTargetListQueryExecutions.AMAZON_ATHENA_LIST_QUERY_EXECUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueryExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.list_query_executions(
        XAmzTargetListQueryExecutions.AMAZON_ATHENA_LIST_QUERY_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueryExecutionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListQueryExecutionsErrorBody](amazon_athena/errors/list_query_executions_error.py)&#93;</code>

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
<summary><code>def start_query_execution(x_amz_target: XAmzTargetStartQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.start_query_execution(XAmzTargetStartQueryExecution.AMAZON_ATHENA_START_QUERY_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartQueryExecutionErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.start_query_execution(
        XAmzTargetStartQueryExecution.AMAZON_ATHENA_START_QUERY_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartQueryExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[StartQueryExecutionErrorBody](amazon_athena/errors/start_query_execution_error.py)&#93;</code>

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
<summary><code>def stop_query_execution(x_amz_target: XAmzTargetStopQueryExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.query_executions.stop_query_execution(XAmzTargetStopQueryExecution.AMAZON_ATHENA_STOP_QUERY_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopQueryExecutionErrorBody
```

**Async**

```python
try:
    await async_client.query_executions.stop_query_execution(
        XAmzTargetStopQueryExecution.AMAZON_ATHENA_STOP_QUERY_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopQueryExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[StopQueryExecutionErrorBody](amazon_athena/errors/stop_query_execution_error.py)&#93;</code>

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
<summary><code>def get_session(x_amz_target: XAmzTargetAmazonAthenaSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.session.get_session(XAmzTargetAmazonAthenaSessionApi.AMAZON_ATHENA_GET_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
```

**Async**

```python
try:
    await async_client.session.get_session(XAmzTargetAmazonAthenaSessionApi.AMAZON_ATHENA_GET_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetSessionErrorBody](amazon_athena/errors/get_session_error.py)&#93;</code>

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
<summary><code>def list_sessions(x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.session.list_sessions(XAmzTargetListSessions.AMAZON_ATHENA_LIST_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

**Async**

```python
try:
    await async_client.session.list_sessions(XAmzTargetListSessions.AMAZON_ATHENA_LIST_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListSessionsErrorBody](amazon_athena/errors/list_sessions_error.py)&#93;</code>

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
<summary><code>def start_session(x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.session.start_session(XAmzTargetStartSession.AMAZON_ATHENA_START_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionErrorBody
```

**Async**

```python
try:
    await async_client.session.start_session(XAmzTargetStartSession.AMAZON_ATHENA_START_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[StartSessionErrorBody](amazon_athena/errors/start_session_error.py)&#93;</code>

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
<summary><code>def create_system_table_configuration(x_amz_target: XAmzTargetAmazonAthenaSystemTableConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.system_table_configuration.create_system_table_configuration(
        XAmzTargetAmazonAthenaSystemTableConfigurationApi.AMAZON_ATHENA_CREATE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSystemTableConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.system_table_configuration.create_system_table_configuration(
        XAmzTargetAmazonAthenaSystemTableConfigurationApi.AMAZON_ATHENA_CREATE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSystemTableConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateSystemTableConfigurationErrorBody](amazon_athena/errors/create_system_table_configuration_error.py)&#93;</code>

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
<summary><code>def delete_system_table_configuration(x_amz_target: XAmzTargetDeleteSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.system_table_configuration.delete_system_table_configuration(
        XAmzTargetDeleteSystemTableConfiguration.AMAZON_ATHENA_DELETE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSystemTableConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.system_table_configuration.delete_system_table_configuration(
        XAmzTargetDeleteSystemTableConfiguration.AMAZON_ATHENA_DELETE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSystemTableConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteSystemTableConfigurationErrorBody](amazon_athena/errors/delete_system_table_configuration_error.py)&#93;</code>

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
<summary><code>def get_system_table_configuration(x_amz_target: XAmzTargetGetSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.system_table_configuration.get_system_table_configuration(
        XAmzTargetGetSystemTableConfiguration.AMAZON_ATHENA_GET_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSystemTableConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.system_table_configuration.get_system_table_configuration(
        XAmzTargetGetSystemTableConfiguration.AMAZON_ATHENA_GET_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSystemTableConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetSystemTableConfigurationErrorBody](amazon_athena/errors/get_system_table_configuration_error.py)&#93;</code>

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
<summary><code>def update_system_table_configuration(x_amz_target: XAmzTargetUpdateSystemTableConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.system_table_configuration.update_system_table_configuration(
        XAmzTargetUpdateSystemTableConfiguration.AMAZON_ATHENA_UPDATE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSystemTableConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.system_table_configuration.update_system_table_configuration(
        XAmzTargetUpdateSystemTableConfiguration.AMAZON_ATHENA_UPDATE_SYSTEM_TABLE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSystemTableConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateSystemTableConfigurationErrorBody](amazon_athena/errors/update_system_table_configuration_error.py)&#93;</code>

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
<summary><code>def get_table_metadata(x_amz_target: XAmzTargetAmazonAthenaTableMetadataApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.table_metadata_api.get_table_metadata(
        XAmzTargetAmazonAthenaTableMetadataApi.AMAZON_ATHENA_GET_TABLE_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTableMetadataErrorBody
```

**Async**

```python
try:
    await async_client.table_metadata_api.get_table_metadata(
        XAmzTargetAmazonAthenaTableMetadataApi.AMAZON_ATHENA_GET_TABLE_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTableMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetTableMetadataErrorBody](amazon_athena/errors/get_table_metadata_error.py)&#93;</code>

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
<summary><code>def list_table_metadata(x_amz_target: XAmzTargetListTableMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.table_metadata_api.list_table_metadata(XAmzTargetListTableMetadata.AMAZON_ATHENA_LIST_TABLE_METADATA)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTableMetadataErrorBody
```

**Async**

```python
try:
    await async_client.table_metadata_api.list_table_metadata(
        XAmzTargetListTableMetadata.AMAZON_ATHENA_LIST_TABLE_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTableMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListTableMetadataErrorBody](amazon_athena/errors/list_table_metadata_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAmazonAthenaTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.list_tags_for_resource(XAmzTargetAmazonAthenaTagsApi.AMAZON_ATHENA_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.list_tags_for_resource(XAmzTargetAmazonAthenaTagsApi.AMAZON_ATHENA_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_athena/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.tag_resource2(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
```

**Async**

```python
try:
    await async_client.tags.tag_resource2(XAmzTargetTagResource.AMAZON_ATHENA_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[TagResource2ErrorBody](amazon_athena/errors/tag_resource2_error.py)&#93;</code>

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
<summary><code>def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.untag_resource2(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource2ErrorBody
```

**Async**

```python
try:
    await async_client.tags.untag_resource2(XAmzTargetUntagResource.AMAZON_ATHENA_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UntagResource2ErrorBody](amazon_athena/errors/untag_resource2_error.py)&#93;</code>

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
<summary><code>def create_work_group(x_amz_target: XAmzTargetAmazonAthenaWorkGroupsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.work_groups.create_work_group(XAmzTargetAmazonAthenaWorkGroupsApi.AMAZON_ATHENA_CREATE_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkGroupErrorBody
```

**Async**

```python
try:
    await async_client.work_groups.create_work_group(
        XAmzTargetAmazonAthenaWorkGroupsApi.AMAZON_ATHENA_CREATE_WORK_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[CreateWorkGroupErrorBody](amazon_athena/errors/create_work_group_error.py)&#93;</code>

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
<summary><code>def delete_work_group(x_amz_target: XAmzTargetDeleteWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.work_groups.delete_work_group(XAmzTargetDeleteWorkGroup.AMAZON_ATHENA_DELETE_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkGroupErrorBody
```

**Async**

```python
try:
    await async_client.work_groups.delete_work_group(XAmzTargetDeleteWorkGroup.AMAZON_ATHENA_DELETE_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[DeleteWorkGroupErrorBody](amazon_athena/errors/delete_work_group_error.py)&#93;</code>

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
<summary><code>def get_work_group(x_amz_target: XAmzTargetGetWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.work_groups.get_work_group(XAmzTargetGetWorkGroup.AMAZON_ATHENA_GET_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkGroupErrorBody
```

**Async**

```python
try:
    await async_client.work_groups.get_work_group(XAmzTargetGetWorkGroup.AMAZON_ATHENA_GET_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[GetWorkGroupErrorBody](amazon_athena/errors/get_work_group_error.py)&#93;</code>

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
<summary><code>def list_work_groups(x_amz_target: XAmzTargetListWorkGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.work_groups.list_work_groups(XAmzTargetListWorkGroups.AMAZON_ATHENA_LIST_WORK_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkGroupsErrorBody
```

**Async**

```python
try:
    await async_client.work_groups.list_work_groups(XAmzTargetListWorkGroups.AMAZON_ATHENA_LIST_WORK_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[ListWorkGroupsErrorBody](amazon_athena/errors/list_work_groups_error.py)&#93;</code>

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
<summary><code>def update_work_group(x_amz_target: XAmzTargetUpdateWorkGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.work_groups.update_work_group(XAmzTargetUpdateWorkGroup.AMAZON_ATHENA_UPDATE_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkGroupErrorBody
```

**Async**

```python
try:
    await async_client.work_groups.update_work_group(XAmzTargetUpdateWorkGroup.AMAZON_ATHENA_UPDATE_WORK_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_athena/core/exceptions.py)&#91;[UpdateWorkGroupErrorBody](amazon_athena/errors/update_work_group_error.py)&#93;</code>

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

