# KeywordInsights

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Insights for keyword reporting rows.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object KeywordInsights
```

## Discussion

The `KeywordInsights` object provides performance insights attached to a keyword report row. Currently includes bid recommendation data.

### Example

```json
{
  "bidRecommendation": {
    "suggestedBidAmount": 2.35
  }
}
```

## Properties

- `bidRecommendation` (ReportingKeywordBidRecommendation): Suggested bid information for this keyword. See [`ReportingKeywordBidRecommendation`](./reportingkeywordbidrecommendation.md). Read-only.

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
- [type LowVolumeSearchTermField](./lowvolumesearchtermfield.md)
  Fields you can select, filter, and sort on.
- [type LowVolumeSearchTermTimeZone](./lowvolumesearchtermtimezone.md)
  The time zone for the report, fixed to UTC.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/keywordinsights)*