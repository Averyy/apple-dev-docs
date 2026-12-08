# Get Change History Detail

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve field-level before and after values for a single entity change.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint returns the complete field-level change record for a single entity within a transaction. The response contains a `details` array of [`ActivityDetail`](./activitydetail.md) objects, each holding a `changes` array of field change objects. Each change object captures the `field` name, `oldValues`, and `newValues` as string arrays. To page through a large `changes` array, use `limit` and `offset`. This differs from the `offset` and `pageSize` paging that [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) uses. See [`Pagination`](./pagination.md).

This endpoint is ad account scoped, so every request requires the `X-AP-Context` header with your `adAccountId`. See [Managing Ad Accounts and API Access](./access-overview.md). The `field` names in each change are API field names. To look up what a field means, see the data object for the entity type in the `detailId`, such as [`Campaign`](./campaign.md), [`AdGroup`](./adgroup.md), [`Keyword`](./keyword.md), or [`Ad`](./ad.md).

What populates `oldValues` and `newValues` depends on the event type that produced the change.

| Event Type | `oldValues` | `newValues` |
| --- | --- | --- |
| `CREATE` | Empty array | Set to values at creation |
| `UPDATE` | Previous field value | Updated field value |
| `DELETE` | Previous field value | Updated field value, such as `deleted` set to `true` |

## Payload Examples

**Campaign Update**:

### Request

Retrieve field-level details for a campaign update that changed two fields in the same transaction: it re-enables `status` and increases `dailyBudget`.

```
GET /v1/change-history/Campaign.444555666.txn_abc123def456
```

### Response

```json
{
 "pagination": {
   "offset": 0,
   "pageSize": 1,
   "totalCount": 1
 },
 "result": [
   {
     "transactionId": "txn_abc123def456",
     "detailId": "Campaign.444555666.txn_abc123def456",
     "eventType": "UPDATE",
     "entityType": "Campaign",
     "entityId": "444555666",
     "eventTime": "2025-03-15T14:30:00.000Z",
     "userType": "CUSTOMER_API",
     "modifiedBy": "555666777",
     "entityMetaData": {
       "name": "AwayFinder - Summer App Promo"
     },
     "details": [
       {
         "transactionId": "txn_abc123def456",
         "changes": [
           {
             "field": "status",
             "oldValues": [
               "PAUSED"
             ],
             "newValues": [
               "ENABLED"
             ]
           },
           {
             "field": "dailyBudget",
             "oldValues": [
               "50.00"
             ],
             "newValues": [
               "100.00"
             ]
           }
         ]
       }
     ]
   }
 ]
}
```

**Ad Group Create**:

### Request

Retrieve field-level details for a new ad group creation. The `oldValues` field is empty for all fields on `CREATE` events.

```
GET /v1/change-history/AdGroup.888999333.txn_def789ghi012
```

### Response

```json
{
 "pagination": {
   "offset": 0,
   "pageSize": 1,
   "totalCount": 1
 },
 "result": [
   {
     "transactionId": "txn_def789ghi012",
     "detailId": "AdGroup.888999333.txn_def789ghi012",
     "eventType": "CREATE",
     "entityType": "AdGroup",
     "entityId": "888999333",
     "eventTime": "2025-03-10T09:15:00.000Z",
     "userType": "CUSTOMER",
     "modifiedBy": "12345678",
     "entityMetaData": {
       "name": "AwayFinder — Broad Match — US",
       "campaignId": "444555777"
     },
     "details": [
       {
         "transactionId": "txn_def789ghi012",
         "changes": [
           {
             "field": "name",
             "oldValues": [],
             "newValues": [
               "AwayFinder — Broad Match — US"
             ]
           },
           {
             "field": "status",
             "oldValues": [],
             "newValues": [
               "ENABLED"
             ]
           },
           {
             "field": "defaultBidAmount",
             "oldValues": [],
             "newValues": [
               "2.50"
             ]
           },
           {
             "field": "campaignId",
             "oldValues": [],
             "newValues": [
               "444555777"
             ]
           }
         ]
       }
     ]
   }
 ]
}
```

**Keyword Delete**:

### Request

Retrieve field-level details for a deleted keyword. Deletion is a soft delete, so the `deleted` flag changes from `false` to `true`.

```
GET /v1/change-history/Keyword.777888999.txn_jkl345mno678
```

### Response

```json
{
 "pagination": {
   "offset": 0,
   "pageSize": 1,
   "totalCount": 1
 },
 "result": [
   {
     "transactionId": "txn_jkl345mno678",
     "detailId": "Keyword.777888999.txn_jkl345mno678",
     "eventType": "DELETE",
     "entityType": "Keyword",
     "entityId": "777888999",
     "eventTime": "2025-03-05T11:00:00.000Z",
     "userType": "CUSTOMER_API",
     "modifiedBy": "98765432",
     "entityMetaData": {
       "text": "fitness tracker",
       "matchType": "BROAD",
       "status": "ENABLED",
       "deleted": "true",
       "adGroupId": "888999111",
       "campaignId": "444555666"
     },
     "details": [
       {
         "transactionId": "txn_jkl345mno678",
         "changes": [
           {
             "field": "deleted",
             "oldValues": [
               "false"
             ],
             "newValues": [
               "true"
             ]
           },
           {
             "field": "modificationTime",
             "oldValues": [
               "2025-03-04T16:20:00.000"
             ],
             "newValues": [
               "2025-03-05T11:00:00.000"
             ]
           }
         ]
       }
     ]
   }
 ]
}
```

## Endpoint

`GET https://api.ads.apple.com/v1/change-history/{detailId}`

## Parameters

### Path Parameters

- `detailId` (string) *(required)*: The composite identifier for the entity change to retrieve, in the form `EntityType.entityId.txnId` (for example, `Campaign.444555666.txn_abc123def456`). Path parameter.

### Query Parameters

- `limit` (integer): Maximum number of entries to return from the `changes` array. Defaults to `100`.

  **Default**: `100`
- `offset` (integer): Zero-based index of the first `changes` entry to return. Defaults to `0`.

  **Default**: `0`

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Responses

- `200` OK (`ChangeDetailsResponse`, `application/json`): Successful operation. Returns [`ChangeDetailsResponse`](./changedetailsresponse.md) (`result`: array of [`ChangeDetails`](./changedetails.md)).
- `400` Bad Request (`Error`, `application/json`): Bad Request. Returns [`ErrorMessage`](./errormessage.md).
- `401` Unauthorized (`Error`, `application/json`): Unauthorized. See [Managing Ad Accounts and API Access](./access-overview.md) for how to obtain and send a bearer token.
- `403` Forbidden (`Error`, `application/json`): Forbidden. Check the `X-AP-Context` header and your role. See [Managing Ad Accounts and API Access](./access-overview.md).
- `404` Not Found (`Error`, `application/json`): Not Found. Returns [`ErrorMessage`](./errormessage.md).
- `429` Too Many Requests (`Error`, `application/json`): Rate Limit Exceeded. Returns [`ErrorMessage`](./errormessage.md). See [Applying Rate Limits](./rate-limits.md) for the headers and backoff strategy.
- `500` Internal Server Error (`Error`, `application/json`): Internal Server Error. Returns [`ErrorMessage`](./errormessage.md).

## See Also

- [Query Change History](./query-audit-summary-grouped-by-transaction.md)
  Query audit summaries grouped by transaction across a specified time range.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/get-change-details-by-detailid)*