# LowVolumeSearchTermQueryRequest

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Defines the fields, filters, time range, sorting, and paging for a query.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LowVolumeSearchTermQueryRequest
```

## Fields

Use `fields` to choose which properties each returned object includes. If `fields` is omitted, null, or empty, all properties are returned. Mandatory fields are always returned, even if you don’t list them. Optional fields are returned only when requested. An unrecognized field name returns a 400 error. See [`LowVolumeSearchTermField`](./lowvolumesearchtermfield.md) for the full list of values.

| Field | Returned | Description |
| --- | --- | --- |
| `week` | Always | Start date of the fiscal week. |
| `promotedObjectId` | Always | Adam ID of the promoted app. |
| `appName` | Always | Name of the promoted app. |
| `countryOrRegion` | Always | Country or region code. |
| `adAccountId` | Always | The ad account the row belongs to. |
| `searchTerm` | Always | The search term. |
| `localSpend` | Always | Total spend for the row. |
| `impressions` | Always | Number of impressions. |
| `pctLowVolumeImpressions` | Always | Percent of impressions that standard search term reports hide. |
| `taps` | When requested | Number of taps. |
| `ttr` | When requested | Tap-through rate. |
| `tapInstalls` | When requested | Number of tap-through installs. |
| `tapInstallRate` | When requested | Tap-to-install conversion rate. |
| `cpt` | When requested | Average cost per tap. |
| `tapInstallCPI` | When requested | Average cost per tap-through install. |

## Example

```json
{
  "fields": [
    "taps",
    "tapInstalls",
    "cpt"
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
  "sorting": [
    {
      "field": "impressions",
      "order": "DESC"
    }
  ],
  "timeRange": {
    "start": "2026-10-04",
    "end": "2026-10-31",
    "granularity": "WEEKLY_SUN_SAT"
  },
  "pagination": {
    "offset": 0,
    "pageSize": 20
  }
}
```

## Properties

- `fields` ([LowVolumeSearchTermField]): Names of the response properties to include in each returned object. If omitted, null, or empty, all properties are returned. Mandatory fields are always returned. See the Fields table below this list for the allowed values and behavior.
- `filters` ([Filter]) *(required)*: Filter conditions. A `promotedObjectId` filter is mandatory. See [Filterable Fields](./query-app-low-volume-search-term-data.md#Filterable-Fields) for the supported fields and operators.
- `sorting` ([Sorting]): Sort criteria. Maximum two sort fields. Default `impressions` DESC.
- `timeRange` (LowVolumeSearchTermTimeRange) *(required)*: The date window to query. Timezone is fixed to UTC. See [`LowVolumeSearchTermTimeRange`](./lowvolumesearchtermtimerange.md) for range limits.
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
- [object SearchTermPopularityQueryRequest](./searchtermpopularityqueryrequest.md)
  Request body for the search term popularity query endpoint.
- [object SearchTermPopularityQueryResponse](./searchtermpopularityqueryresponse.md)
  A response wrapper for search term popularity query results.
- [object SearchTermPopularityRow](./searchtermpopularityrow.md)
  A single search term popularity data row.
- [object SearchTermPopularityTimeRange](./searchtermpopularitytimerange.md)
  Time range for search term popularity queries.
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

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermqueryrequest)*