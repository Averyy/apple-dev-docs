# LowVolumeSearchTermQueryResponse

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

The low volume search term rows returned for a query, with paging details.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LowVolumeSearchTermQueryResponse
```

## Discussion

Each row in `result.rows` includes the following fields. See [`LowVolumeSearchTermRow`](./lowvolumesearchtermrow.md) for field descriptions.

| Field | Returned |
| --- | --- |
| `week` | Always |
| `promotedObjectId` | Always |
| `appName` | Always |
| `countryOrRegion` | Always |
| `adAccountId` | Always |
| `searchTerm` | Always |
| `localSpend` | Always |
| `impressions` | Always |
| `pctLowVolumeImpressions` | Always |
| `taps` | Optional |
| `ttr` | Optional |
| `tapInstalls` | Optional |
| `tapInstallRate` | Optional |
| `cpt` | Optional |
| `tapInstallCPI` | Optional |

### Example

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
        "pctLowVolumeImpressions": 100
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

## Properties

- `result` (LowVolumeSearchTermResultContainer): Container object holding the matching rows. Contains a `rows` array of [`LowVolumeSearchTermRow`](./lowvolumesearchtermrow.md) objects. See [`LowVolumeSearchTermResultContainer`](./lowvolumesearchtermresultcontainer.md). Read-only.
- `pagination` (ResponsePagination): Pagination metadata for the current result page, including `offset`, `pageSize`, and `totalCount` (the total number of rows that match the query across all pages). Read-only.
- `error` (Error): See [`Error`](./error.md) for details. Read-only.

## See Also

- [object ImpressionShareQueryRequest](./impressionsharequeryrequest.md)
  Request body for the impression share query endpoint.
- [object ImpressionShareQueryResponse](./impressionsharequeryresponse.md)
  The impression share query endpoint returns this response wrapper.
- [object ImpressionShareRow](./impressionsharerow.md)
  A single impression share data row.
- [object ImpressionShareTimeRange](./impressionsharetimerange.md)
  Time range for impression share queries.
- [object ImpressionShareOptions](./impressionshareoptions.md)
  Report options for impression share queries.
- [object SearchTermPopularityQueryRequest](./searchtermpopularityqueryrequest.md)
  Request body for the search term popularity query endpoint.
- [object SearchTermPopularityQueryResponse](./searchtermpopularityqueryresponse.md)
  A response wrapper for search term popularity query results.
- [object SearchTermPopularityRow](./searchtermpopularityrow.md)
  A single search term popularity data row.
- [object SearchTermPopularityTimeRange](./searchtermpopularitytimerange.md)
  Time range for search term popularity queries.
- [object LowVolumeSearchTermQueryRequest](./lowvolumesearchtermqueryrequest.md)
  Defines the fields, filters, time range, sorting, and paging for a query.
- [object LowVolumeSearchTermRow](./lowvolumesearchtermrow.md)
  One low volume search term’s metrics for an app, country or region, and week.
- [object LowVolumeSearchTermTimeRange](./lowvolumesearchtermtimerange.md)
  The date window to report on, up to 28 days.
- [type LowVolumeSearchTermField](./lowvolumesearchtermfield.md)
  Fields you can select, filter, and sort on.
- [type LowVolumeSearchTermTimeZone](./lowvolumesearchtermtimezone.md)
  The time zone for the report, fixed to UTC.
- [type LowVolumeSearchTermGranularity](./lowvolumesearchtermgranularity.md)
  The reporting period, fixed to a Sunday-through-Saturday week.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermqueryresponse)*