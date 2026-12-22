# Query Budget Orders

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Returns a filtered, sorted, and paginated list of budget orders.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint finds budget orders by name, status, or date range, or retrieves them across an ad account. Narrow and order the result set with `filters`, `sorting`, and `pagination`.

See [`QueryFilterOperator`](./queryfilteroperator.md) for the full set of supported comparison operators.

Users with organization-level permissions don’t need the `X-AP-Context` header. Users limited to specific ad accounts must send it. See [Budget Orders Endpoints](./budget-orders-endpoints.md).

### Filterable Fields

| Field | Type | Operators | Sortable | Description |
| --- | --- | --- | --- | --- |
| `deleted` | boolean | `EQUALS`, `IN` | No | Whether the budget order has been soft-deleted. |
| `id` | integer | `EQUALS`, `IN` | Yes | System-assigned unique identifier for the budget order. |
| `name` | string | `EQUALS`, `IN`, `LIKE`, `STARTS_WITH`, `ENDS_WITH` | Yes | The budget order’s display name. |
| `orgId` | integer | `EQUALS` | No | The organization that owns the budget order. |
| `adAccountIds` | array of integers | `EQUALS`, `IN` | No | The ad accounts the budget order is assigned to. |
| `systemStatus` | string (enum) | `EQUALS`, `IN` | Yes | The budget order’s current status. See [`BudgetSystemStatus`](./budgetsystemstatus.md). |
| `systemStatusReasons` | array of strings (enum) | `CONTAINS_ANY`, `CONTAINS_ALL`, `NOT_CONTAINS_ANY`, `NOT_CONTAINS_ALL`, `IS_NULL`, `IS_NOT_NULL` | No | Reasons contributing to the current `systemStatus`. See [`BudgetSystemStatusReason`](./budgetsystemstatusreason.md). |
| `startTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | Yes | The budget order’s scheduled start date and time. |
| `endTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | Yes | The budget order’s scheduled end date and time. |
| `creationTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | Yes | Timestamp when the budget order was created. |
| `modificationTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | Yes | Timestamp of the last modification to the budget order. |

The `value` and `invoiceDetail` fields aren’t filterable. The request body is a [`QueryRequest`](./queryrequest.md) composed of [`QueryFilter`](./queryfilter.md) conditions and [`QuerySort`](./querysort.md) directives ([`QuerySortOrder`](./querysortorder.md)), controlled by [`QueryPagination`](./querypagination.md).

## Payload Examples

### Request

Query all active budget orders for an ad account, sorted by name.

```http
POST /v1/shared-budgets/query

{
 "filters": [
   {
     "field": "deleted",
     "operator": "EQUALS",
     "value": false
   }
 ],
 "sorting": [
   {
     "field": "name",
     "order": "ASC"
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 20,
   "fetchTotalCount": true
 }
}
```

### Response

```json
{
 "result": [
   {
     "id": 777890001,
     "name": "AwayFinder - Q3 2025 Budget",
     "orgId": 555666777,
     "startTime": "2025-07-01T00:00:00.000",
     "endTime": "2025-09-30T23:59:59.000",
     "value": {
       "amount": "20000.00",
       "currency": "USD"
     },
     "adAccountIds": [
       123456789
     ],
     "systemStatus": "ACTIVE",
     "systemStatusReasons": [],
     "invoiceDetail": {
       "orderNumber": "PO-2025-Q3",
       "clientName": "AwayFinder Inc.",
       "billingEmail": "billing@awayfinder.com"
     },
     "deleted": false,
     "creationTime": "2025-06-01T10:00:00.000",
     "modificationTime": "2025-06-01T10:00:00.000"
   },
   {
     "id": 777890002,
     "name": "AwayFinder - Q4 2025 Budget",
     "orgId": 555666777,
     "startTime": "2025-10-01T00:00:00.000",
     "endTime": "2025-12-31T23:59:59.000",
     "value": {
       "amount": "25000.00",
       "currency": "USD"
     },
     "adAccountIds": [
       123456789
     ],
     "systemStatus": "INACTIVE",
     "systemStatusReasons": [
       "SCHEDULE_PENDING"
     ],
     "invoiceDetail": {
       "orderNumber": "PO-2025-Q4",
       "clientName": "AwayFinder Inc.",
       "billingEmail": "billing@awayfinder.com"
     },
     "deleted": false,
     "creationTime": "2025-06-01T10:30:00.000",
     "modificationTime": "2025-06-01T10:30:00.000"
   }
 ],
 "pagination": {
   "totalCount": 2,
   "offset": 0,
   "pageSize": 20
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/shared-budgets/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string)

## Request Body

**Content-Type**: `application/json`  
**Type**: `QueryRequest`

## Responses

- `200` OK (`SharedBudgetQueryResponse`, `application/json`): Successful operation. Returns [`SharedBudgetQueryResponse`](./sharedbudgetqueryresponse.md) (`result`: array of [`SharedBudget`](./sharedbudget.md)).
- `400` Bad Request (`ErrorResponse`, `application/json`): Bad Request. Returns [`ErrorResponse`](./errorresponse.md).
- `401` Unauthorized (`ErrorResponse`, `application/json`): Unauthorized.
- `403` Forbidden (`ErrorResponse`, `application/json`): Forbidden. See [Budget Orders Endpoints](./budget-orders-endpoints.md) for `X-AP-Context` requirements.
- `404` Not Found (`ErrorResponse`, `application/json`): Resource not found. Returns [`ErrorResponse`](./errorresponse.md).
- `429` Too Many Requests (`ErrorResponse`, `application/json`): Rate Limit Exceeded. See [Applying Rate Limits](./rate-limits.md).
- `500` Internal Server Error (`ErrorResponse`, `application/json`): Internal Server Error. Returns [`ErrorResponse`](./errorresponse.md).

## See Also

- [Get a Budget Order by ID](./get-shared-budgets-_id_.md)
  Retrieves a single budget order by its ID.
- [Create a Budget Order](./post-shared-budgets.md)
  Creates a budget order that can be assigned to campaigns within an ad account.
- [Update a Budget Order](./put-shared-budgets-_id_.md)
  Updates mutable fields of an existing budget order by its unique identifier.
- [Delete a Budget Order](./delete-shared-budgets-_id_.md)
  Soft-deletes a budget order by its unique identifier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/post-shared-budgets-query)*