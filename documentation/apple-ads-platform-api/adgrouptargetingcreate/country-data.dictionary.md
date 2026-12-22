# AdGroupTargetingCreate.Country

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Country-level geographic targeting.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingCreate.Country
```

## Discussion

Country IDs are returned by [`Search Geo Locations`](../searches-for-a-list-of-geo-locations.md) or [`Query Geo Locations`](../gets-a-list-of-geo-locations.md) (`supplySource=APPSTORE`). Used with App Store campaigns. Uses the [`TargetingDataCreate`](../targetingdatacreate.md) `include`/`exclude` shape.

```json
"country": {
  "include": [
    "1125"
  ]
}
```

## Properties

- `include` ([string]): A country ID to restrict delivery to that market. Mutable.
- `exclude` ([string]): Has no effect. `country` is include-only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingcreate/country-data.dictionary)*