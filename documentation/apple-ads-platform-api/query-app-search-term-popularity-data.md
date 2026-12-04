# Search Term Popularity Query

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve the relative search volume ranking of search terms for a given App Store genre and country or region.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint returns the most popular search terms for a given App Store genre and country, showing top search terms by search volume. To discover high-volume terms to target during campaign setup, use this data.

See [`Filter`](./filter.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Description |
| --- | --- | --- | --- |
| `week` | string | `IN` | Available only when `granularity` is `WEEKLY_SUN_SAT`. Values must be valid week boundary dates. |
| `month` | string | `IN` | Available only when `granularity` is `MONTHLY`. |
| `countryOrRegion` | string | `EQUALS`, `IN` | App Store country or region code to scope results to. Use `IN` with an array to query multiple countries or regions in one request. |
| `genre` | string | `EQUALS`, `IN` | App Store genre name. Enumeration values are: BUSINESS, EDUCATION, ENTERTAINMENT, FINANCE, FOOD_DRINK, GAMES, HEALTH_FITNESS, LIFESTYLE, NEW_PUBLICATION, PHOTO_VIDEO, PRODUCTIVITY_UTILITIES, SHOPPING, SOCIAL_NETWORKING, SPORTS, TRAVEL. |
| `searchTerm` | string | `EQUALS`, `IN`, `CONTAINS`, `STARTS_WITH` | The search term text. `CONTAINS` and `STARTS_WITH` match case-insensitively. |
| `rankInGenre` | integer | `EQUALS`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | `BETWEEN` requires exactly two values. |
| `searchPopularityInGenre` | integer | `EQUALS`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | `BETWEEN` requires exactly two values. |
| `searchPopularity1to100` | integer | `EQUALS`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | `BETWEEN` requires exactly two values. |
| `searchPopularity1to5` | integer | `EQUALS`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | `BETWEEN` requires exactly two values. |

### Sortable Fields

All fields are sortable. There is a maximum two sort fields per request.

| Field | Sort Directions | Default |
| --- | --- | --- |
| `week` | `ASC`, `DESC` | — |
| `month` | `ASC`, `DESC` | — |
| `countryOrRegion` | `ASC`, `DESC` | — |
| `genre` | `ASC`, `DESC` | 1st: `ASC` |
| `searchTerm` | `ASC`, `DESC` | — |
| `rankInGenre` | `ASC`, `DESC` | 2nd: `ASC` |
| `searchPopularityInGenre` | `ASC`, `DESC` | — |
| `searchPopularity1to100` | `ASC`, `DESC` | — |
| `searchPopularity1to5` | `ASC`, `DESC` | — |

## Payload Examples

**Weekly, US Productivity**:

Retrieve the top search terms in the US Productivity genre for a specific week.

### Request

Fetches weekly search term popularity for the US Productivity genre over a single week, sorted by `rankInGenre` ascending to surface the highest-volume terms first.

```http
POST /v1/insights/apps/search-term-popularity/query

{
 "filters": [
   {
     "field": "countryOrRegion",
     "operator": "EQUALS",
     "value": "US"
   },
   {
     "field": "genre",
     "operator": "EQUALS",
     "value": "PRODUCTIVITY_UTILITIES"
   }
 ],
 "timeRange": {
   "start": "2025-01-05",
   "end": "2025-01-11",
   "granularity": "WEEKLY_SUN_SAT"
 },
 "sorting": [
   {
     "field": "rankInGenre",
     "order": "ASC"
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
       "week": "2025-01-12",
       "countryOrRegion": "US",
       "genre": "PRODUCTIVITY_UTILITIES",
       "searchTerm": "task manager",
       "rankInGenre": 1,
       "searchPopularityInGenre": 95,
       "searchPopularity1to100": 88,
       "searchPopularity1to5": 5
     },
     {
       "week": "2025-01-12",
       "countryOrRegion": "US",
       "genre": "PRODUCTIVITY_UTILITIES",
       "searchTerm": "to do list app",
       "rankInGenre": 2,
       "searchPopularityInGenre": 89,
       "searchPopularity1to100": 84,
       "searchPopularity1to5": 5
     },
     {
       "week": "2025-01-12",
       "countryOrRegion": "US",
       "genre": "PRODUCTIVITY_UTILITIES",
       "searchTerm": "calendar planner",
       "rankInGenre": 3,
       "searchPopularityInGenre": 76,
       "searchPopularity1to100": 72,
       "searchPopularity1to5": 4
     }
   ]
 },
 "pagination": {
   "offset": 0,
   "pageSize": 20
 }
}
```

**Monthly, Multi-Country**:

Retrieve monthly search term popularity across multiple countries to identify global keyword opportunities.

### Request

Fetches monthly search term popularity for the Travel genre across three countries (US, GB, DE) over a two-month period, sorted by `searchPopularity1to100` descending to surface globally high-volume terms.

```http
POST /v1/insights/apps/search-term-popularity/query

{
 "filters": [
   {
     "field": "countryOrRegion",
     "operator": "IN",
     "value": [
       "US",
       "GB",
       "DE"
     ]
   },
   {
     "field": "genre",
     "operator": "EQUALS",
     "value": "TRAVEL"
   }
 ],
 "timeRange": {
   "start": "2024-10-01",
   "end": "2024-11-01",
   "granularity": "MONTHLY"
 },
 "sorting": [
   {
     "field": "searchPopularity1to100",
     "order": "DESC"
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 50
 }
}
```

### Response

```json
{
 "result": {
   "rows": [
     {
       "month": "2024-10",
       "countryOrRegion": "US",
       "genre": "TRAVEL",
       "searchTerm": "flight tracker",
       "rankInGenre": 1,
       "searchPopularityInGenre": 98,
       "searchPopularity1to100": 91,
       "searchPopularity1to5": 5
     },
     {
       "month": "2024-10",
       "countryOrRegion": "GB",
       "genre": "TRAVEL",
       "searchTerm": "flight tracker",
       "rankInGenre": 2,
       "searchPopularityInGenre": 92,
       "searchPopularity1to100": 87,
       "searchPopularity1to5": 5
     }
   ]
 },
 "pagination": {
   "offset": 0,
   "pageSize": 50
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/insights/apps/search-term-popularity/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `SearchTermPopularityQueryRequest`

## Responses

- `200` OK (`SearchTermPopularityQueryResponse`, `application/json`): Successful response. Returns [`SearchTermPopularityQueryResponse`](./searchtermpopularityqueryresponse.md) (`result`: [`SearchTermPopularityResultContainer`](./searchtermpopularityresultcontainer.md)).
- `400` Bad Request (`Error`, `application/json`): Bad Request. Returns [`Error`](./error.md).
- `401` Unauthorized (`Error`, `application/json`): Unauthorized.
- `403` Forbidden (`Error`, `application/json`): Forbidden.
- `404` Not Found (`Error`, `application/json`): Not Found. Returns [`Error`](./error.md).
- `429` Too Many Requests (`Error`, `application/json`): Rate Limit Exceeded. Returns [`Error`](./error.md).
- `500` Internal Server Error (`Error`, `application/json`): Internal Server Error. Returns [`Error`](./error.md).

## See Also

- [Impression Share Query](./query-app-impression-share-data.md)
  Retrieve impression share data showing how often your ads appear relative to total eligible impressions for a given search term and country.
- [Low Volume Search Term Query](./query-app-low-volume-search-term-data.md)
  Retrieve aggregated weekly low volume search term data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/query-app-search-term-popularity-data)*