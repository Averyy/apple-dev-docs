# ImpressionShareTimeRange

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Time range for impression share queries.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object ImpressionShareTimeRange
```

## Discussion

The `ImpressionShareTimeRange` object specifies the date window and granularity for an impression share report.

### Example

```json
{
  "start": "2025-01-01",
  "end": "2025-01-30",
  "timeZone": "UTC",
  "granularity": "DAILY"
}
```

## Properties

- `start` (date) *(required)*: Start date in YYYY-MM-DD format. When `granularity` is `WEEKLY_SUN_SAT`, this date must be a Sunday. Must be on or after `2020-04-12`.
- `end` (date) *(required)*: End date in YYYY-MM-DD format (inclusive). Must not be in the future (UTC).
- `timeZone` (string): Optional. Fixed to `UTC`, and any other value is rejected. Default: `"UTC"`.

  **Allowed Values**: `UTC`
- `granularity` (string) *(required)*: Aggregation period. `DAILY` aggregates per day, with a maximum window of 30 days (inclusive), and populates the `day` field (not the `week` field) in each row. `WEEKLY_SUN_SAT` aggregates per Sunday-to-Saturday week, with a maximum window of 28 days, and populates the `week` field (not the `day` field) with the Sunday start date. The `start` date must be a Sunday.

  **Allowed Values**: `DAILY`, `WEEKLY_SUN_SAT`

## See Also

- [object ImpressionShareQueryRequest](./impressionsharequeryrequest.md)
  Request body for the impression share query endpoint.
- [object ImpressionShareQueryResponse](./impressionsharequeryresponse.md)
  The impression share query endpoint returns this response wrapper.
- [object ImpressionShareRow](./impressionsharerow.md)
  A single impression share data row.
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

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/impressionsharetimerange)*