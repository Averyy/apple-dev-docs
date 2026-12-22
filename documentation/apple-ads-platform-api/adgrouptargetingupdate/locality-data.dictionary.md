# AdGroupTargetingUpdate.Locality

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

City or locality targeting.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingUpdate.Locality
```

## Discussion

Locality IDs are returned by [`Search Geo Locations`](../searches-for-a-list-of-geo-locations.md) or [`Query Geo Locations`](../gets-a-list-of-geo-locations.md). Applies to App Store and Apple Maps campaigns. Uses the [`TargetingDataUpdate`](../targetingdataupdate.md) `include`/`exclude` shape.

```json
"locality": {
  "include": [
    "155356"
  ]
}
```

## Properties

- `include` ([string]): Locality IDs restricting delivery to those cities. Mutable.
- `exclude` ([string]): Has no effect. `locality` is include-only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingupdate/locality-data.dictionary)*