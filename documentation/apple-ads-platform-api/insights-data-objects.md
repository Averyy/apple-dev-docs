# Insights Data Objects

**Framework**: Apple Ads Platform API  
**Role**: API Collection

Build the request and response objects for impression share, search term popularity, and low volume search term queries.

**Availability**:
- Apple Ads Platform API 1.0+

## Topics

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
- [type LowVolumeSearchTermGranularity](./lowvolumesearchtermgranularity.md)
  The reporting period, fixed to a Sunday-through-Saturday week.
- [object ImpressionShareResultContainer](./impressionshareresultcontainer.md)
  Container holding the array of impression share rows a query returns.
- [object SearchTermPopularityResultContainer](./searchtermpopularityresultcontainer.md)
  Container holding the array of search term popularity rows a query returns.
- [object LowVolumeSearchTermResultContainer](./lowvolumesearchtermresultcontainer.md)
  The array of aggregated weekly low volume search term rows.
- [object KeywordInsights](./keywordinsights.md)
  Insights for keyword reporting rows.
- [object ReportingKeywordBidRecommendation](./reportingkeywordbidrecommendation.md)
  Keyword bid recommendation details, including a suggested bid amount.

## See Also

### Insights
- [Insights Endpoints](./insights-endpoints.md)
  Query impression share, search term popularity, and low volume search term data for your apps.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/insights-data-objects)*