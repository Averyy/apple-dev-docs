# LowVolumeSearchTermRow

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

One low volume search term’s metrics for an app, country or region, and week.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LowVolumeSearchTermRow
```

## Discussion

Each `LowVolumeSearchTermRow` represents one search term for one app, country or region, and fiscal week. Amounts are in the ad account’s currency.

### Example

```json
{
  "week": "2026-10-04",
  "promotedObjectId": "123456789",
  "appName": "AwayFinder",
  "countryOrRegion": "US",
  "adAccountId": "987654321",
  "searchTerm": "weekend trip planner",
  "localSpend": {
    "amount": "4.20",
    "currency": "USD"
  },
  "impressions": 38,
  "pctLowVolumeImpressions": 100,
  "taps": 3,
  "ttr": 0.0789,
  "tapInstalls": 1,
  "tapInstallRate": 0.3333,
  "cpt": {
    "amount": "1.40",
    "currency": "USD"
  },
  "tapInstallCPI": {
    "amount": "4.20",
    "currency": "USD"
  }
}
```

## Topics

### Dictionaries
- [object LowVolumeSearchTermRow.Cpt](./lowvolumesearchtermrow/cpt-data.dictionary.md)
  Average cost per tap.
- [object LowVolumeSearchTermRow.LocalSpend](./lowvolumesearchtermrow/localspend-data.dictionary.md)
  Total spend in the ad account’s currency.
- [object LowVolumeSearchTermRow.TapInstallCPI](./lowvolumesearchtermrow/tapinstallcpi-data.dictionary.md)
  Average cost per tap-through install.

## Properties

- `week` (date): Start date of the fiscal week, a Sunday, in `YYYY-MM-DD` format. Always included in the response. Read-only.
- `promotedObjectId` (string): The Adam ID (App Store app identifier) of the promoted app. Always included in the response. Read-only.
- `appName` (string): Name of the promoted app. `null` when the app name isn’t available. Always included in the response. Read-only.
- `countryOrRegion` (string): ISO country or region code (for example, `US`, `CA`, `GB`). Always included in the response. Read-only.
- `adAccountId` (string): The ad account (campaign group) the row belongs to. Always included in the response. Read-only.
- `searchTerm` (string): The search term. Always included in the response. Read-only.
- `localSpend` (LowVolumeSearchTermRow.LocalSpend): Total spend for the row, in the ad account’s currency. Always included in the response. Read-only.
- `impressions` (int64): Number of impressions for the search term during the week. Always included in the response. Read-only.
- `pctLowVolumeImpressions` (integer): Whole percent (0 to 100) of the search term’s impressions that the standard search term reports hide because they fall on an ad group and day with fewer than 10 impressions. `0` means none were hidden and `100` means all were hidden. The value rounds down, except any nonzero value below 1 returns `1`, so `0` always means fully visible. A term with taps but no impressions returns `100`. Always included in the response. Read-only.
- `taps` (int64): Number of taps for the search term during the week. Read-only.
- `ttr` (double): Tap-through rate (taps divided by impressions). `null` when `impressions` is 0. Read-only.
- `tapInstalls` (int64): Number of installs attributed to taps (tap-through installs) during the week. Read-only.
- `tapInstallRate` (double): Conversion rate from taps to tap-through installs (`tapInstalls` divided by `taps`). `null` when `taps` is 0. Read-only.
- `cpt` (LowVolumeSearchTermRow.Cpt): Average cost per tap (`localSpend` divided by `taps`), in the ad account’s currency. `null` when `taps` is 0. Read-only.
- `tapInstallCPI` (LowVolumeSearchTermRow.TapInstallCPI): Average cost per tap-through install (`localSpend` divided by `tapInstalls`), in the ad account’s currency. `null` when `tapInstalls` is 0. Read-only.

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
- [object LowVolumeSearchTermTimeRange](./lowvolumesearchtermtimerange.md)
  The date window to report on, up to 28 days.
- [type LowVolumeSearchTermField](./lowvolumesearchtermfield.md)
  Fields you can select, filter, and sort on.
- [type LowVolumeSearchTermTimeZone](./lowvolumesearchtermtimezone.md)
  The time zone for the report, fixed to UTC.
- [type LowVolumeSearchTermGranularity](./lowvolumesearchtermgranularity.md)
  The reporting period, fixed to a Sunday-through-Saturday week.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermrow)*