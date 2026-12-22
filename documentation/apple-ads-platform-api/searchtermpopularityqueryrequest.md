# SearchTermPopularityQueryRequest

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Request body for the search term popularity query endpoint.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object SearchTermPopularityQueryRequest
```

## Fields

Use `fields` to choose which properties each returned object includes. If `fields` is omitted, null, or empty, all properties are returned. Mandatory fields are always returned, even if you don’t list them. Optional fields are returned only when requested.

| Field | Returned | Description |
| --- | --- | --- |
| `week` | Always for `WEEKLY_SUN_SAT` | The date immediately following the completed weekly range. |
| `month` | Always for `MONTHLY` | Calendar month of the report snapshot in `YYYY-MM` format. |
| `countryOrRegion` | Always | Country or region code. |
| `genre` | Always | App Store genre classification. |
| `searchTerm` | Always | The search term. |
| `rankInGenre` | When requested | Rank of the search term by search volume within its country or region and genre. |
| `searchPopularityInGenre` | When requested | Popularity within country or region and genre on a 1 to 100 scale. |
| `searchPopularity1to100` | When requested | Popularity across all genres within the country or region on a 1 to 100 scale. |
| `searchPopularity1to5` | When requested | Popularity across all genres within the country or region on a 1 to 5 scale. |

See [`SearchTermPopularityRow`](./searchtermpopularityrow.md) for full field descriptions.

## Example

```json
{
  "fields": [
    "rankInGenre",
    "searchPopularityInGenre",
    "searchPopularity1to100",
    "searchPopularity1to5"
  ],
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
  "sorting": [
    {
      "field": "rankInGenre",
      "order": "ASC"
    }
  ],
  "timeRange": {
    "start": "2025-01-05",
    "end": "2025-01-11",
    "granularity": "WEEKLY_SUN_SAT"
  },
  "pagination": {
    "offset": 0,
    "pageSize": 20
  }
}
```

## Properties

- `fields` ([string]) *(required)*: Names of the response properties to include in each returned object. If omitted, null, or empty, all properties are returned. Mandatory fields are always returned. See the Fields table below this list for the allowed values and behavior.

  **Allowed Values**: `countryOrRegion`, `genre`, `searchTerm`, `rankInGenre`, `searchPopularityInGenre`, `searchPopularity1to100`, `searchPopularity1to5`
- `filters` ([Filter]): Filter conditions to scope results to specific countries or genres. See [Filterable Fields](./query-app-search-term-popularity-data.md#Filterable-Fields) for `genre` values matching App Store genre names.
- `sorting` ([Sorting]): Sort criteria. Maximum two sort fields. Default genre ASC, `rankInGenre` ASC.
- `timeRange` (SearchTermPopularityTimeRange) *(required)*: timeRange is required and specifies the date window to query. Timezone is fixed to UTC. See [`SearchTermPopularityTimeRange`](./searchtermpopularitytimerange.md) for granularity rules.
- `pagination` (RequestPagination): See [`RequestPagination`](./requestpagination.md) for details. This endpoint caps `pageSize` at 5000.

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

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/searchtermpopularityqueryrequest)*