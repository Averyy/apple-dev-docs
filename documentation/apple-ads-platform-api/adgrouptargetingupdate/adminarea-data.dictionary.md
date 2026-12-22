# AdGroupTargetingUpdate.AdminArea

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

State or province (administrative area) targeting.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingUpdate.AdminArea
```

## Discussion

Admin area IDs are returned by [`Search Geo Locations`](../searches-for-a-list-of-geo-locations.md) or [`Query Geo Locations`](../gets-a-list-of-geo-locations.md). Used with App Store and Apple Maps campaigns. Uses the [`TargetingDataUpdate`](../targetingdataupdate.md) `include`/`exclude` shape.

```json
"adminArea": {
  "include": [
    "2068"
  ]
}
```

## Properties

- `include` ([string]): Admin area IDs to restrict delivery to those states or provinces. Mutable.
- `exclude` ([string]): Has no effect. `adminArea` is include-only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingupdate/adminarea-data.dictionary)*