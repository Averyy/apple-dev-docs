# Search Terms Report

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve performance metrics for the actual search terms that triggered keyword matches.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

Search term reports show the actual user-entered queries that matched a keyword and generated an impression. Each row contains the `searchTermText` field and the associated `keyword` object, allowing you to map observed search behavior back to specific bid keywords.

Use search term data to:

- Discover high-performing search terms to promote to dedicated exact-match keywords.
- Identify irrelevant queries to exclude as negative keywords with [`Create a Negative Keyword`](./post-negative-keywords.md).
- Understand match expansion breadth for BROAD-match keywords.

Filter by the required `campaignId` in the `filters` array, optionally narrowed further by `adGroupId`.

See [`Filter`](./filter.md) for the full set of supported comparison operators.

## Request Body

See [`AppsReportingRequest`](./appsreportingrequest.md). For the `SEARCHTERM` entity, results are returned newest first by default, and neither `id` nor `creationTime` is a valid `sorting` field.

### groupBy Dimensions

`deviceClass`, `countryOrRegion`

The following dimensions are **not** supported for the `SEARCHTERM` entity: `ageRange`, `gender`, `countryCode`, `adminArea`, `locality`.

Date range requirements vary by granularity: `DAILY` is capped at a 90-day span, while `WEEKLY` and `MONTHLY` require spans of at least 14 and 90 days respectively. `HOURLY` isn’t available for this entity.

| Granularity | Constraint |
| --- | --- |
| `DAILY` | Date range must span 90 days or less. |
| `HOURLY` | **Not supported** for the `SEARCHTERM` entity. |
| `WEEKLY` | Date range must span at least 14 days. |
| `MONTHLY` | Date range must span at least 90 days. |

To request a single day of data, omit `granularity` entirely. For a single-day request, the response returns results in `totalMetrics` only, since there is no `granularMetrics` breakdown to compute.

Search term reporting has several additional restrictions, including a required `ORTZ` timezone and privacy-based suppression of low-volume terms.

| Constraint | Detail |
| --- | --- |
| `EMPTY_METRICS` option | Not supported for `SEARCHTERM`. |
| Timezone | Only `ORTZ` is supported. `UTC` is excluded for search term reporting. |
| HOURLY granularity | Not available for search terms. |
| Privacy threshold | Low-volume search terms may be suppressed or aggregated to protect user privacy. |

## Payload Examples

**Search Terms for Ad Group**:

Retrieve daily search term metrics for all keywords in a specific ad group. Results show the exact user queries that triggered impressions.

### Request

Filters by `campaignId`, narrowed to a specific ad group with `adGroupId`, with no `groupBy` dimension, returning daily search term metrics for all matched queries in January 2025 using the account’s reporting timezone.

```http
POST /v1/reports/apps/searchterms/query

{
 "pagination": {
   "offset": 0,
   "pageSize": 20
 },
 "filters": [
   {
     "field": "campaignId",
     "operator": "EQUALS",
     "value": "444555666"
   },
   {
     "field": "adGroupId",
     "operator": "EQUALS",
     "value": "555666777"
   }
 ],
 "timeRange": {
   "start": "2025-01-01",
   "end": "2025-01-31",
   "timeZone": "ORTZ",
   "granularity": "DAILY"
 }
}
```

### Response

```json
{
 "result": {
   "rows": [
     {
       "metadata": {
         "campaignId": 444555666,
         "adAccountId": 123456789,
         "searchTermText": "best productivity app 2025",
         "searchTermSource": "AUTO",
         "keyword": {
           "id": 888999000,
           "campaignId": 444555666,
           "adAccountId": 123456789,
           "deleted": false,
           "text": "productivity app",
           "status": "ENABLED",
           "matchType": "BROAD",
           "bid": {
             "amount": "0.35",
             "currency": "USD"
           },
           "adGroupId": 555666777,
           "modificationTime": "2024-12-15T08:00:00.000",
           "creationTime": "2024-11-01T08:00:00.000",
           "displayStatus": "RUNNING",
           "adGroup": {
             "name": "Productivity - Broad Match",
             "deleted": false
           }
         },
         "adGroupId": 555666777,
         "adGroup": {
           "name": "Productivity - Broad Match",
           "deleted": false
         }
       },
       "totalMetrics": {
         "localSpend": {
           "amount": "45.00",
           "currency": "USD"
         },
         "impressions": 3000,
         "taps": 150,
         "ttr": 0.05,
         "cpt": {
           "amount": "0.30",
           "currency": "USD"
         },
         "tapInstalls": 35,
         "totalInstalls": 42
       },
       "granularMetrics": [
         {
           "date": "2025-01-01",
           "localSpend": {
             "amount": "1.50",
             "currency": "USD"
           },
           "impressions": 100,
           "taps": 5,
           "tapInstalls": 1
         }
       ]
     },
     {
       "metadata": {
         "campaignId": 444555666,
         "adAccountId": 123456789,
         "searchTermText": "task management tools",
         "searchTermSource": "TARGETED",
         "keyword": {
           "id": 888999001,
           "campaignId": 444555666,
           "adAccountId": 123456789,
           "deleted": false,
           "text": "task manager",
           "status": "ENABLED",
           "matchType": "BROAD",
           "bid": {
             "amount": "0.32",
             "currency": "USD"
           },
           "adGroupId": 555666777,
           "modificationTime": "2024-12-15T08:00:00.000",
           "creationTime": "2024-11-01T08:00:00.000",
           "displayStatus": "RUNNING",
           "adGroup": {
             "name": "Productivity - Broad Match",
             "deleted": false
           }
         },
         "adGroupId": 555666777,
         "adGroup": {
           "name": "Productivity - Broad Match",
           "deleted": false
         }
       },
       "totalMetrics": {
         "localSpend": {
           "amount": "28.50",
           "currency": "USD"
         },
         "impressions": 1900,
         "taps": 95,
         "ttr": 0.05,
         "tapInstalls": 22
       },
       "granularMetrics": [
         {
           "date": "2025-01-01",
           "localSpend": {
             "amount": "0.90",
             "currency": "USD"
           },
           "impressions": 60,
           "taps": 3,
           "tapInstalls": 1
         }
       ]
     }
   ],
   "summary": {
     "grandTotal": {
       "localSpend": {
         "amount": "73.50",
         "currency": "USD"
       },
       "impressions": 4900,
       "taps": 245,
       "tapInstalls": 57
     }
   }
 },
 "pagination": {
   "totalCount": 2,
   "offset": 0,
   "pageSize": 20
 }
}
```

**Weekly**:

Retrieve weekly search term metrics for a campaign. Weekly granularity requires the date range to span at least 14 days.

### Request

Filters by `campaignId` with no `groupBy` dimension and uses weekly granularity over a 2-month window, well over the 14-day minimum required for weekly reporting.

```http
POST /v1/reports/apps/searchterms/query

{
 "pagination": {
   "offset": 0,
   "pageSize": 50
 },
 "filters": [
   {
     "field": "campaignId",
     "operator": "EQUALS",
     "value": "444555666"
   }
 ],
 "timeRange": {
   "start": "2024-10-01",
   "end": "2024-12-01",
   "timeZone": "ORTZ",
   "granularity": "WEEKLY"
 }
}
```

### Response

```json
{
 "result": {
   "rows": [
     {
       "metadata": {
         "campaignId": 444555666,
         "adAccountId": 123456789,
         "searchTermText": "organize tasks",
         "searchTermSource": "TARGETED",
         "keyword": {
           "id": 888999002,
           "campaignId": 444555666,
           "adAccountId": 123456789,
           "deleted": false,
           "text": "task organizer",
           "status": "ENABLED",
           "matchType": "BROAD",
           "bid": {
             "amount": "0.40",
             "currency": "USD"
           },
           "adGroupId": 555666777,
           "modificationTime": "2024-12-15T08:00:00.000",
           "creationTime": "2024-11-01T08:00:00.000",
           "displayStatus": "RUNNING",
           "adGroup": {
             "name": "Productivity - Broad Match",
             "deleted": false
           }
         },
         "adGroupId": 555666777,
         "adGroup": {
           "name": "Productivity - Broad Match",
           "deleted": false
         }
       },
       "totalMetrics": {
         "localSpend": {
           "amount": "120.00",
           "currency": "USD"
         },
         "impressions": 8000,
         "taps": 400,
         "tapInstalls": 96
       },
       "granularMetrics": [
         {
           "date": "2024-10-07",
           "localSpend": {
             "amount": "18.00",
             "currency": "USD"
           },
           "impressions": 1200,
           "taps": 60,
           "tapInstalls": 14
         }
       ]
     }
   ],
   "summary": {
     "grandTotal": {
       "localSpend": {
         "amount": "120.00",
         "currency": "USD"
       },
       "impressions": 8000,
       "taps": 400,
       "tapInstalls": 96
     }
   }
 },
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 50
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/reports/apps/searchterms/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `AppsReportingRequest`

## Responses

- `200` OK (`AppsSearchTermReportResponse`, `application/json`): Successful response. Returns [`AppsSearchTermReportResponse`](./appssearchtermreportresponse.md) (`result`: [`AppsSearchTermResultContainer`](./appssearchtermresultcontainer.md)).
- `400` Bad Request (`Error`, `application/json`): Bad Request. Returns [`ErrorResponse`](./errorresponse.md).
- `401` Unauthorized (`Error`, `application/json`): Unauthorized.
- `403` Forbidden (`Error`, `application/json`): Forbidden.
- `404` Not Found (`Error`, `application/json`): Not Found. Returns [`ErrorResponse`](./errorresponse.md).
- `429` Too Many Requests (`Error`, `application/json`): Rate Limit Exceeded. Returns [`ErrorResponse`](./errorresponse.md).
- `500` Internal Server Error (`Error`, `application/json`): Internal Server Error. Returns [`ErrorResponse`](./errorresponse.md).

## See Also

- [Campaigns Report](./get-app-campaign-reports.md)
  Retrieve performance metrics for campaigns.
- [Ad Groups Report](./get-app-ad-group-reports.md)
  Retrieve performance metrics for ad groups.
- [Ads Report](./get-app-ad-reports.md)
  Retrieve performance metrics for ads.
- [Keywords Report](./get-app-keyword-reports.md)
  Retrieve performance metrics for keywords.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/get-app-search-term-reports)*