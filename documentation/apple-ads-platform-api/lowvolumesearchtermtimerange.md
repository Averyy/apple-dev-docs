# LowVolumeSearchTermTimeRange

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

The date window to report on, up to 28 days.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LowVolumeSearchTermTimeRange
```

## Discussion

The `LowVolumeSearchTermTimeRange` object specifies the date window for a low volume search term report. The range spans at most 28 days and `start` can be at most 65 weeks in the past. The endpoint returns a fiscal week when its Sunday falls inside the range.

### Example

```json
{
  "start": "2026-10-04",
  "end": "2026-10-31",
  "timeZone": "UTC",
  "granularity": "WEEKLY_SUN_SAT"
}
```

## Properties

- `start` (date) *(required)*: The start date of the range, in `YYYY-MM-DD` format.
- `end` (date) *(required)*: The end date of the range, in `YYYY-MM-DD` format.
- `timeZone` (LowVolumeSearchTermTimeZone): Timezone. Fixed to `UTC`. Not user-configurable. See [`LowVolumeSearchTermTimeZone`](./lowvolumesearchtermtimezone.md).

  **Default**: `UTC`
- `granularity` (LowVolumeSearchTermGranularity) *(required)*: Aggregation period. Only `WEEKLY_SUN_SAT` is supported, which uses fixed Sunday through Saturday weeks. See [`LowVolumeSearchTermGranularity`](./lowvolumesearchtermgranularity.md).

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
- [object LowVolumeSearchTermQueryResponse](./lowvolumesearchtermqueryresponse.md)
  The low volume search term rows returned for a query, with paging details.
- [object LowVolumeSearchTermRow](./lowvolumesearchtermrow.md)
  One low volume search term’s metrics for an app, country or region, and week.
- [type LowVolumeSearchTermField](./lowvolumesearchtermfield.md)
  Fields you can select, filter, and sort on.
- [type LowVolumeSearchTermTimeZone](./lowvolumesearchtermtimezone.md)
  The time zone for the report, fixed to UTC.
- [type LowVolumeSearchTermGranularity](./lowvolumesearchtermgranularity.md)
  The reporting period, fixed to a Sunday-through-Saturday week.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermtimerange)*