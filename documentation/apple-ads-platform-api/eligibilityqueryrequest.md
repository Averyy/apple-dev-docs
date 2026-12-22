# EligibilityQueryRequest

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

The request body for querying app eligibility.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object EligibilityQueryRequest
```

## Discussion

The `EligibilityQueryRequest` object is the request body for the eligibility query endpoint. To filter, paginate, and sort the app eligibility records returned, use it.

The `filters` array accepts `QueryFilter` objects targeting filterable fields on the eligibility resource. Combine multiple filters to narrow results. An `adamId` filter with the `EQUALS` operator is required. Requests without it return an error.

The `filters` array supports the following fields:

| Field | Description |
| --- | --- |
| `adamId` | The Adam ID of the app |
| `supplyPlacement` | The supply placement being checked |
| `supplySource` | The supply source being checked |
| `countryOrRegion` | The country or region evaluated |
| `deviceClass` | The device class evaluated |
| `state` | Eligibility state: `ELIGIBLE` or `INELIGIBLE` |

### Example

```json
{
  "filters": [
    {
      "field": "adamId",
      "operator": "EQUALS",
      "value": 123456789
    }
  ],
  "sorting": [
    {
      "field": "countryOrRegion",
      "order": "ASC"
    }
  ],
  "pagination": {
    "offset": 0,
    "pageSize": 20
  }
}
```

## Properties

- `filters` ([QueryFilter]): See [`QueryFilter`](./queryfilter.md) for details.
- `sorting` ([QuerySort]): See [`QuerySort`](./querysort.md) for details.
- `pagination` (QueryPagination): See [`QueryPagination`](./querypagination.md) for details.
- `fields` ([string]): Names of the response properties to include in each returned object. If omitted, null, or empty, all properties are returned. Some properties are returned by default, whether or not they are listed.

## See Also

- [object EligibilityQueryResponse](./eligibilityqueryresponse.md)
  The paginated response object for an app eligibility query.
- [object RejectionReasonResponse](./rejectionreasonresponse.md)
  The response object for a rejection reason operation.
- [object AppDetailsResponse](./appdetailsresponse.md)
  The response object for a get app details operation.
- [object AppDetails](./appdetails.md)
  Application details and metadata.
- [object EligibilityResponse](./eligibilityresponse.md)
  The response object describing an app’s eligibility for a specific supply placement, supply source, country or region, and device class.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/eligibilityqueryrequest)*