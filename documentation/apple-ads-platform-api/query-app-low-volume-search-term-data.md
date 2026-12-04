# Low Volume Search Term Query

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve aggregated weekly low volume search term data.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

The new Weekly Low Volume Search Term report aggregates search terms across the entire app and storefront, rather than per ad group, to expose significantly more search terms than the traditional search term reports while still maintaining user privacy. Each row covers one search term for one app, country or region, and Sunday-through-Saturday week, with amounts in the ad account’s currency.

See [`Filter`](./filter.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Description |
| --- | --- | --- | --- |
| `promotedObjectId` | string | `EQUALS`, `IN` | Required. The Adam ID of the promoted app. |
| `countryOrRegion` | string | `EQUALS`, `IN` | Optional. Country or region code to scope results to. |
| `searchTerm` | string | `EQUALS`, `IN`, `CONTAINS`, `STARTS_WITH` | Optional. The search term. |
| `week` | string (date) | `IN` | Optional. Filter by week start date. |
| `localSpend`, `impressions`, or any other metric field | number | `EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | Optional. Filter by metric value. |

### Request Rules

- You must filter on `promotedObjectId`.
- Timezone is fixed to UTC and `granularity` is `WEEKLY_SUN_SAT`.
- The endpoint returns a fiscal week when its Sunday falls inside the requested time range, so it doesn’t return a partial week at the start of the range.
- The time range spans at most 28 days, and `start` can be at most 65 weeks in the past.
- Maximum `pageSize` is 5000.

### Sortable Fields

There is a maximum of two sort fields per request. Rows sort by `impressions` descending unless `sorting` is provided.

### Returned Fields

Each row always includes `week`, `promotedObjectId`, `appName`, `countryOrRegion`, `adAccountId`, `searchTerm`, `localSpend`, `impressions`, and `pctLowVolumeImpressions`. The optional fields are `taps`, `ttr`, `tapInstalls`, `tapInstallRate`, `cpt`, and `tapInstallCPI`. See [`LowVolumeSearchTermRow`](./lowvolumesearchtermrow.md) for field descriptions.

## Payload Examples

Retrieve the low volume search terms for one app over a four-week range.

### Request

Fetches weekly low volume search terms for one app, with all optional fields selected, sorted by `impressions` descending.

```http
POST /v1/insights/apps/searchterm-low-volume/query

{
 "fields": [
   "taps",
   "ttr",
   "tapInstalls",
   "tapInstallRate",
   "cpt",
   "tapInstallCPI"
 ],
 "filters": [
   {
     "field": "promotedObjectId",
     "operator": "IN",
     "value": [
       "123456789"
     ]
   }
 ],
 "timeRange": {
   "start": "2026-10-04",
   "end": "2026-10-31",
   "granularity": "WEEKLY_SUN_SAT"
 },
 "sorting": [
   {
     "field": "impressions",
     "order": "DESC"
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 20
 }
}
```

### Response

```json
{
 "result": {
   "rows": [
     {
       "week": "2026-10-04",
       "promotedObjectId": "123456789",
       "appName": "AwayFinder",
       "countryOrRegion": "US",
       "adAccountId": "987654321",
       "searchTerm": "weekend trip planner",
       "localSpend": {
         "amount": "4.20",
         "currency": "USD"
       },
       "impressions": 38,
       "pctLowVolumeImpressions": 100,
       "taps": 3,
       "ttr": 0.0789,
       "tapInstalls": 1,
       "tapInstallRate": 0.3333,
       "cpt": {
         "amount": "1.40",
         "currency": "USD"
       },
       "tapInstallCPI": {
         "amount": "4.20",
         "currency": "USD"
       }
     }
   ]
 },
 "pagination": {
   "offset": 0,
   "pageSize": 20,
   "totalCount": 1
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/insights/apps/searchterm-low-volume/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `LowVolumeSearchTermQueryRequest`

## Responses

- `200` OK (`LowVolumeSearchTermQueryResponse`, `application/json`): Successful response. Returns [`LowVolumeSearchTermQueryResponse`](./lowvolumesearchtermqueryresponse.md) (`result`: [`LowVolumeSearchTermResultContainer`](./lowvolumesearchtermresultcontainer.md)).
- `400` Bad Request (`Error`, `application/json`): Bad Request. Returns [`Error`](./error.md).
- `401` Unauthorized (`Error`, `application/json`): Unauthorized.
- `403` Forbidden (`Error`, `application/json`): Forbidden.
- `404` Not Found (`Error`, `application/json`): Not Found. Returns [`Error`](./error.md).
- `429` Too Many Requests (`Error`, `application/json`): Rate Limit Exceeded. Returns [`Error`](./error.md).
- `500` Internal Server Error (`Error`, `application/json`): Internal Server Error. Returns [`Error`](./error.md).

## See Also

- [Impression Share Query](./query-app-impression-share-data.md)
  Retrieve impression share data showing how often your ads appear relative to total eligible impressions for a given search term and country.
- [Search Term Popularity Query](./query-app-search-term-popularity-data.md)
  Retrieve the relative search volume ranking of search terms for a given App Store genre and country or region.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/query-app-low-volume-search-term-data)*