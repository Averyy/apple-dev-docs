# Query Rejection Reasons

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Query ad creative rejection reasons for apps and return why each ad creative failed approval.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint retrieves a list of ad creative rejection reasons based on filtering and pagination criteria. See [`CreativeRejectionReason`](./creativerejectionreason.md) for the full field reference, including the `reasonLevel` values.

See [`QueryFilterOperator`](./queryfilteroperator.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Sortable | Description |
| --- | --- | --- | --- | --- |
| `id` | integer | `EQUALS`, `IN` | Yes | System-assigned identifier for the rejection reason record. |
| `adamId` | integer (int64) | `EQUALS`, `IN` | Yes | The Adam ID of the app whose product page triggered the rejection |
| `countryOrRegion` | string | `EQUALS`, `IN` | Yes | Country or region code. |
| `languageCode` | string | `EQUALS`, `IN` | Yes | BCP-47 language code, for example `en-US`. |
| `reasonCode` | string | `EQUALS`, `IN` | Yes | Code for the specific rejection reason. |
| `reasonLevel` | string | `EQUALS`, `IN` | Yes | The level at which the rejection applies. |
| `reasonType` | string | `EQUALS`, `IN` | Yes | Type of rejection reason. |
| `supplyPlacement` | string | `EQUALS`, `IN` | No | Supply placement for the rejection. |
| `supplySource` | string | `EQUALS`, `IN` | Yes | Supply source for the rejection. |

Other [`CreativeRejectionReason`](./creativerejectionreason.md) fields, such as `comment`, aren’t filterable. The request body is a [`QueryRequest`](./queryrequest.md) composed of [`QueryFilter`](./queryfilter.md) conditions and [`QuerySort`](./querysort.md) directives ([`QuerySortOrder`](./querysortorder.md)), controlled by [`QueryPagination`](./querypagination.md).

This endpoint returns 20 rows when `pageSize` is omitted and allows a `pageSize` of up to 5000, higher than the standard 1000. Larger values return an `INVALID_INPUT` error.

## Payload Examples

### Request

```http
POST /v1/rejection-reasons/apps/query

{
 "filters": [
   {
     "field": "adamId",
     "operator": "EQUALS",
     "value": 123456789
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 20
 },
 "sorting": [
   {
     "field": "id",
     "order": "DESC"
   }
 ]
}
```

### Response

```json
{
 "result": [
   {
     "id": 112233445,
     "adamId": 123456789,
     "productPageId": "1a2b3c4d-0001",
     "assetId": null,
     "supplySource": "APPSTORE",
     "supplyPlacement": "APPSTORE_SEARCH_RESULTS",
     "countryOrRegion": "US",
     "languageCode": "en-US",
     "reasonType": "REJECTION_REASON",
     "reasonCode": "APP_NOT_ELIGIBLE",
     "comment": null,
     "reasonLevel": "CUSTOM_PRODUCT_PAGE_LOCALE"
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

`POST https://api.ads.apple.com/v1/rejection-reasons/apps/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `CreativeRejectionReasonQueryRequest`

## Responses

- `200` OK (`CreativeRejectionReasonQueryResponse`, `application/json`)
- `400` Bad Request (`Error`, `application/json`)
- `401` Unauthorized (`Error`, `application/json`)
- `403` Forbidden (`Error`, `application/json`)
- `404` Not Found (`Error`, `application/json`)
- `429` Too Many Requests (`Error`, `application/json`)
- `500` Internal Server Error (`Error`, `application/json`)

## See Also

### Related Documentation
- [App Eligibility Endpoints](./app-eligibility-endpoints.md)
  Check whether apps qualify to run ads and look up rejection reasons for creatives.
- [Check App Eligibility](./find-apps-eligibilities.md)
  Check whether an app is eligible to run on certain Apple Ads placements and in specific countries or regions.
- [Get Rejection Reasons](./gets-rejection-reasons-by-id.md)
  Retrieve the details of an ad creative rejection reason by ID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/find-rejection-reasons)*