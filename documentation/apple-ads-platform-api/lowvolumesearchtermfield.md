# LowVolumeSearchTermField

**Framework**: Apple Ads Platform API  
**Kind**: typealias  
**Role**: Type

Fields you can select, filter, and sort on.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
string LowVolumeSearchTermField
```

## Possible Values

- `week`: Start date of the fiscal week. Mandatory.
- `promotedObjectId`: Adam ID of the promoted app. Mandatory.
- `appName`: Name of the promoted app. Mandatory.
- `countryOrRegion`: Country or region code. Mandatory.
- `adAccountId`: The ad account the row belongs to. Mandatory.
- `searchTerm`: The search term. Mandatory.
- `localSpend`: Total spend for the row. Mandatory.
- `impressions`: Number of impressions. Mandatory.
- `pctLowVolumeImpressions`: Percent of impressions that standard search term reports hide. Mandatory.
- `taps`: Number of taps.
- `ttr`: Tap-through rate.
- `tapInstalls`: Number of tap-through installs.
- `tapInstallRate`: Tap-to-install conversion rate.
- `cpt`: Average cost per tap.
- `tapInstallCPI`: Average cost per tap-through install.

## Discussion

The mandatory fields are always returned. The remaining fields are optional. See [`LowVolumeSearchTermRow`](./lowvolumesearchtermrow.md) for field descriptions.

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
- [object LowVolumeSearchTermTimeRange](./lowvolumesearchtermtimerange.md)
  The date window to report on, up to 28 days.
- [type LowVolumeSearchTermTimeZone](./lowvolumesearchtermtimezone.md)
  The time zone for the report, fixed to UTC.
- [type LowVolumeSearchTermGranularity](./lowvolumesearchtermgranularity.md)
  The reporting period, fixed to a Sunday-through-Saturday week.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermfield)*