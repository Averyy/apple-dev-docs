# ImpressionShareQueryRequest

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Request body for the impression share query endpoint.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object ImpressionShareQueryRequest
```

## Fields

Use `fields` to choose which properties each returned object includes. If `fields` is omitted, null, or empty, all properties are returned.

| Field | Description |
| --- | --- |
| `day` | Date of the data point. Returned for `DAILY` granularity. |
| `week` | Week of the data point. Returned for `WEEKLY_SUN_SAT` granularity. |
| `appName` | Name of the app. |
| `promotedObjectId` | Identifier of the promoted object. |
| `countryOrRegion` | Country or region of the data point. |
| `searchTerm` | Search term the data applies to. |
| `lowImpressionShare` | Low end of the impression share range. |
| `highImpressionShare` | High end of the impression share range. |
| `rank` | Rank of the app for the search term. Returned only when requested or when `fields` is omitted. |
| `searchPopularity1to5` | Search popularity of the term on a scale of 1 to 5. |

Granularity affects the date column:

- The date column is added automatically based on `timeRange.granularity`, even if you don’t request it. This is `day` for `DAILY` and `week` for `WEEKLY_SUN_SAT`.
- `day` can’t be requested with `WEEKLY_SUN_SAT`.
- `week` can’t be requested with `DAILY`.

## Example

```json
{
  "fields": [],
  "filters": [
    {
      "field": "promotedObjectId",
      "operator": "EQUALS",
      "value": "123456789"
    },
    {
      "field": "countryOrRegion",
      "operator": "EQUALS",
      "value": "US"
    }
  ],
  "sorting": [
    {
      "field": "highImpressionShare",
      "order": "DESC"
    }
  ],
  "timeRange": {
    "start": "2025-01-01",
    "end": "2025-01-07",
    "timeZone": "UTC",
    "granularity": "DAILY"
  },
  "pagination": {
    "offset": 0,
    "pageSize": 20
  },
  "options": {
    "impressionShareReportType": "FIRST_SLOT"
  }
}
```

## Topics

### Dictionaries
- [object ImpressionShareQueryRequest.Pagination](./impressionsharequeryrequest/pagination-data.dictionary.md)

## Properties

- `fields` ([string]): Names of the response properties to include in each returned object. If omitted, null, or empty, all properties are returned. See the Fields table below this list for the allowed values and behavior.

  **Allowed Values**: `day`, `week`, `appName`, `promotedObjectId`, `countryOrRegion`, `searchTerm`, `lowImpressionShare`, `highImpressionShare`, `rank`, `searchPopularity1to5`
- `filters` ([Filter]): Filter conditions. All filters are optional. See [`Filter`](./filter.md) for the supported operators.
- `sorting` ([Sorting]): Sort criteria. Maximum 2 sort fields. Any response field can be sorted on. Default is `day` descending for `DAILY` and `week` descending for `WEEKLY_SUN_SAT`.
- `timeRange` (ImpressionShareTimeRange) *(required)*: Specifies the date window to query. `timeZone` is optional and fixed to UTC. See [`ImpressionShareTimeRange`](./impressionsharetimerange.md) for details.
- `pagination` (ImpressionShareQueryRequest.Pagination): Pagination controls. Default `pageSize` is `100`. Maximum `pageSize` is `10000`. See [`RequestPagination`](./requestpagination.md) for details.
- `options` (ImpressionShareOptions): Allows additional configuration of the impression share calculation. See [`ImpressionShareOptions`](./impressionshareoptions.md) for details.

## See Also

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
- [object LowVolumeSearchTermQueryResponse](./lowvolumesearchtermqueryresponse.md)
  The low volume search term rows returned for a query, with paging details.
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

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/impressionsharequeryrequest)*