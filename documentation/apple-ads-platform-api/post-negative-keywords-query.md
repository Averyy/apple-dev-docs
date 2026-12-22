# Query Negative Keywords

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Query negative keywords using structured filters, sorting, and pagination.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint queries negative keywords using a standard `QueryRequest` body. The `adGroupId` field is always required. The API returns an error if it is omitted.

- The `adGroupId EQUALS` or `adGroupId IN` filter scopes the query to one or more specific ad groups. The `campaignId` field is optional with these operators. The `adGroupId IN` filter accepts up to 1000 values.
- The `adGroupId IS_NULL` filter combined with a `campaignId EQUALS` filter returns only campaign-level negatives.
- The `adGroupId IS_NOT_NULL` filter combined with a `campaignId EQUALS` filter returns only ad-group-level negatives across the campaign.
- The `adGroupId NOT_EQUALS` filter combined with a `campaignId EQUALS` filter returns ad-group-level negatives, excluding the specified ad group.
- The `campaignId` field only supports `EQUALS`.
- Filtering by `id` (`EQUALS` or `IN`) is exempt from the `adGroupId` requirement, since `id` already fully bounds the query.

The query doesn’t return deleted negative keywords, regardless of any `deleted` filter. Filtering for `deleted EQUALS true` or `deleted IN [true]` returns no records, and `deleted IN [true, false]` returns only non-deleted records.

See [`QueryFilterOperator`](./queryfilteroperator.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Sortable | Description |
| --- | --- | --- | --- | --- |
| `id` | integer | `EQUALS`, `IN` | Yes (default) | The unique identifier for the negative keyword. |
| `adGroupId` | integer | `EQUALS`, `IN`, `NOT_EQUALS`, `IS_NULL`, `IS_NOT_NULL` | Yes | The ad group this negative keyword belongs to. Null if defined at campaign level. |
| `campaignId` | integer | `EQUALS` | Yes | The campaign ID. Negative keywords can be defined at campaign or ad group level. |
| `text` | string | `EQUALS`, `IN`, `STARTS_WITH`, `ENDS_WITH` | Yes | The original advertiser-given keyword text. |
| `matchType` | string (enum) | `EQUALS`, `IN` | Yes | Match type for this negative keyword. See [`KeywordMatchType`](./keywordmatchtype.md). |
| `status` | string (enum) | `EQUALS`, `IN` | Yes | Whether the negative keyword is active or paused. See [`NegativeKeywordStatus`](./negativekeywordstatus.md). |
| `deleted` | boolean | `EQUALS`, `IN` | No | Whether the negative keyword has been deleted. Deleted negative keywords are not returned. |

The request body is a [`QueryRequest`](./queryrequest.md) composed of [`QueryFilter`](./queryfilter.md) conditions and [`QuerySort`](./querysort.md) directives ([`QuerySortOrder`](./querysortorder.md)), controlled by [`QueryPagination`](./querypagination.md).

## Payload Examples

**Query by Ad Group**:

Retrieve negative keywords for one or more specific ad groups using `adGroupId EQUALS` or `adGroupId IN`. `campaignId` is not required with this pattern.

### Request

```http
POST /v1/negative-keywords/query

{
 "filters": [
   {
     "field": "adGroupId",
     "operator": "IN",
     "value": [
       555666777,
       555666778
     ]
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
     "id": 777888998,
     "adAccountId": 123456789,
     "campaignId": 444555666,
     "adGroupId": 555666777,
     "text": "cheap downloads",
     "matchType": "EXACT",
     "status": "ENABLED",
     "deleted": false,
     "creationTime": "2025-01-10T08:05:00.000",
     "modificationTime": "2025-01-10T08:05:00.000"
   }
 ],
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 20
 }
}
```

**Query Campaign Negatives**:

Retrieve campaign-level negative keywords for a campaign by combining a `campaignId EQUALS` filter with `adGroupId IS_NULL`.

### Request

```http
POST /v1/negative-keywords/query

{
 "filters": [
   {
     "field": "campaignId",
     "operator": "EQUALS",
     "value": 444555666
   },
   {
     "field": "adGroupId",
     "operator": "IS_NULL"
   }
 ],
 "sorting": [
   {
     "field": "creationTime",
     "order": "DESC"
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
     "id": 777888999,
     "adAccountId": 123456789,
     "campaignId": 444555666,
     "text": "free app",
     "matchType": "BROAD",
     "status": "ENABLED",
     "deleted": false,
     "creationTime": "2025-01-10T08:00:00.000",
     "modificationTime": "2025-01-10T08:00:00.000"
   },
   {
     "id": 777888997,
     "adAccountId": 123456789,
     "campaignId": 444555666,
     "text": "free trial",
     "matchType": "EXACT",
     "status": "ENABLED",
     "deleted": false,
     "creationTime": "2025-01-09T10:00:00.000",
     "modificationTime": "2025-01-09T10:00:00.000"
   }
 ],
 "pagination": {
   "totalCount": 2,
   "offset": 0,
   "pageSize": 20
 }
}
```

**Query Ad Group Negatives**:

Retrieve all ad group-level negative keywords across every ad group under a campaign. The `adGroupId IS_NOT_NULL` filter excludes campaign-level negatives and returns only those scoped to an ad group.

### Request

```http
POST /v1/negative-keywords/query

{
 "filters": [
   {
     "field": "campaignId",
     "operator": "EQUALS",
     "value": 444555666
   },
   {
     "field": "adGroupId",
     "operator": "IS_NOT_NULL"
   }
 ],
 "sorting": [
   {
     "field": "creationTime",
     "order": "DESC"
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
     "id": 777888998,
     "adAccountId": 123456789,
     "campaignId": 444555666,
     "adGroupId": 555666777,
     "text": "cheap downloads",
     "matchType": "EXACT",
     "status": "ENABLED",
     "deleted": false,
     "creationTime": "2025-01-10T08:05:00.000",
     "modificationTime": "2025-01-10T08:05:00.000"
   }
 ],
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 20
 }
}
```

**Exclude One Ad Group**:

Retrieve ad-group-level negative keywords for a campaign while excluding one specific ad group, using `adGroupId NOT_EQUALS` combined with a `campaignId EQUALS` filter.

### Request

```http
POST /v1/negative-keywords/query

{
 "filters": [
   {
     "field": "campaignId",
     "operator": "EQUALS",
     "value": 444555666
   },
   {
     "field": "adGroupId",
     "operator": "NOT_EQUALS",
     "value": 555666777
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
     "id": 777888996,
     "adAccountId": 123456789,
     "campaignId": 444555666,
     "adGroupId": 555666778,
     "text": "free download",
     "matchType": "BROAD",
     "status": "ENABLED",
     "deleted": false,
     "creationTime": "2025-01-10T08:10:00.000",
     "modificationTime": "2025-01-10T08:10:00.000"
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

`POST https://api.ads.apple.com/v1/negative-keywords/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `QueryRequest`

## Responses

- `200` OK (`NegativeKeywordQueryResponse`, `application/json`)
- `400` Bad Request (`ErrorResponse`, `application/json`)
- `401` Unauthorized (`ErrorResponse`, `application/json`)
- `403` Forbidden (`ErrorResponse`, `application/json`)
- `404` Not Found (`ErrorResponse`, `application/json`)
- `429` Too Many Requests (`ErrorResponse`, `application/json`)
- `500` Internal Server Error (`ErrorResponse`, `application/json`)

## See Also

- [Create a Negative Keyword](./post-negative-keywords.md)
  Create a negative keyword at the campaign or ad group level to prevent ads from showing for unwanted search terms.
- [Get a Negative Keyword](./get-negative-keywords-_id_.md)
  Retrieve a single negative keyword by its unique identifier.
- [Update a Negative Keyword](./put-negative-keywords-_id_.md)
  Update a negative keyword’s status to enable or pause its search term exclusion.
- [Delete a Negative Keyword](./delete-negative-keywords-_id_.md)
  Soft-delete a negative keyword by ID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/post-negative-keywords-query)*