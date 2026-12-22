# Query Rejection Reasons for Brands

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Query paginated policy assignment rejection reason details.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint returns rejection reason details for policy assignments associated with brands. Use it to identify why a creative, asset, or brand entity was rejected so you can take corrective action.

The endpoint returns results as `BrandRejectionReasonResponse` objects, each containing the policy assignment ID, the affected entity, the component that triggered the rejection, and a human-readable rejection code, title, and body.

The request supports standard `filters`, `sorting`, and `pagination` via `PolicyAssignmentQueryRequest`. Filter by `promotedObjectId` to scope results to a specific brand. The endpoint returns only non-deleted rejection reasons.

See [`QueryFilterOperator`](./queryfilteroperator.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Sortable | Description |
| --- | --- | --- | --- | --- |
| `id` | integer | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | Policy assignment identifier. |
| `promotedObjectId` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Scope results to a specific brand. |
| `entityId` | string | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | Identifier of the affected entity. |
| `entityType` | string | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | Type of the affected entity, for example `BUSINESS_BRAND`. |
| `componentType` | string | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | Type of the entity component that triggered the policy, for example `ENTITY_ASSET`. |
| `component` | string | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | Identifier of the specific entity component, for example an asset UUID. |
| `code` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Rejection reason code, for example `PERSONAL_INFORMATION`. |
| `title` | string | `EQUALS`, `NOT_EQUALS`, `LIKE`, `NOT_LIKE` | No | Human-readable title of the rejection reason. |
| `body` | string | `EQUALS`, `NOT_EQUALS`, `LIKE`, `NOT_LIKE` | No | Detailed explanation of the rejection reason. |

The request body is a [`QueryRequest`](./queryrequest.md)-shaped object composed of [`QueryFilter`](./queryfilter.md) conditions and [`QuerySort`](./querysort.md) directives ([`QuerySortOrder`](./querysortorder.md)), controlled by [`QueryPagination`](./querypagination.md).

## Request Body

`PolicyAssignmentQueryRequest`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `filters` | array | No | Array of filter conditions. See Filterable Fields. |
| `sorting` | array | No | Array of sort directives. Each entry specifies a `field` and `order` (`ASC` or `DESC`). |
| `pagination` | object | No | Pagination object with `pageSize` (default: 20), `offset` (default: 0), and optional `fetchTotalCount` (boolean). When `fetchTotalCount` is `true`, the response includes the total count of matching records. |

## Payload Examples

### Request

Query rejection reasons for a specific brand, sorted by ID descending.

```http
POST /v1/rejection-reasons/business-brands/query

{
 "filters": [
   {
     "field": "promotedObjectId",
     "operator": "IN",
     "value": [
       "1001",
       "1002"
     ]
   }
 ],
 "sorting": [
   {
     "field": "id",
     "order": "DESC"
   }
 ],
 "pagination": {
   "pageSize": 20,
   "offset": 0,
   "fetchTotalCount": true
 }
}
```

### Response

```json
{
 "result": [
   {
     "id": 76191,
     "promotedObjectId": "9223372036280979184",
     "promotedObjectType": "BUSINESS_BRAND",
     "entityId": "1582231810777739300",
     "entityType": "BUSINESS_BRAND",
     "componentType": "ENTITY_ASSET",
     "component": "3135832a-0645-5b84-a030-36394cbdbcf6",
     "code": "PERSONAL_INFORMATION",
     "title": "Personal Information",
     "body": "Content containing personally identifiable information is not allowed."
   }
 ],
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 20
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/rejection-reasons/business-brands/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `PolicyAssignmentQueryRequest`

## Responses

- `200` OK (`PolicyAssignmentQueryResponse`, `application/json`)
- `400` Bad Request (`Error`, `application/json`)
- `401` Unauthorized (`Error`, `application/json`)
- `403` Forbidden (`Error`, `application/json`)
- `404` Not Found (`Error`, `application/json`)
- `429` Too Many Requests (`Error`, `application/json`)
- `500` Internal Server Error (`Error`, `application/json`)

## See Also

- [Query Brands](./query-brands.md)
  Retrieve a paginated list of brands using filters and sorting.
- [Get Brand by ID](./get-brand-by-id.md)
  Retrieve a single brand by its unique identifier.
- [Query Business Categories](./query-categories.md)
  Retrieve a paginated list of business categories using filters and sorting.
- [Get Business Category](./get-category-by-id.md)
  Retrieve a single business category by its identifier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/query-policy-assignments-(rejection-reasons)-for-external-consumers)*