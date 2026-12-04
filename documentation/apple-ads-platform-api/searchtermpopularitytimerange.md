# SearchTermPopularityTimeRange

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Time range for search term popularity queries.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object SearchTermPopularityTimeRange
```

## Discussion

The `SearchTermPopularityTimeRange` object specifies the date window and granularity for a search term popularity report. Date format and retention period differ by granularity.

> **Note**: **Note:** For `MONTHLY` granularity, the response truncates the date field to `YYYY-MM`.

### Example

```json
{
  "start": "2025-01-01",
  "end": "2025-03-31",
  "timeZone": "UTC",
  "granularity": "MONTHLY"
}
```

## Properties

- `start` (string) *(required)*: The start date of the range, in `YYYY-MM-DD` format.
- `end` (string) *(required)*: The end date of the range, in `YYYY-MM-DD` format.
- `timeZone` (string): Timezone. Fixed to `UTC`. Not user-configurable. Default: `"UTC"`.

  **Allowed Values**: `UTC`
- `granularity` (string) *(required)*: Aggregation period. `WEEKLY_SUN_SAT` uses fixed Sunday–Saturday weeks and is generated Mondays at 07:00 UTC for the preceding Sunday through Saturday week, with a rolling retention of 65 weeks. `MONTHLY` uses calendar months and is refreshed on the 5th of each month UTC for the prior calendar month, with a rolling retention of 15 months.

  **Allowed Values**: `WEEKLY_SUN_SAT`, `MONTHLY`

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

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/searchtermpopularitytimerange)*