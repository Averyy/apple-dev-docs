# AdGroupTargetingUpdate.Radius

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Radius targeting used with Apple Maps campaigns to restrict delivery to users within a given proximity of the brand’s locations.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingUpdate.Radius
```

## Discussion

In practice, radius targeting applies only to `MAPS_SEARCH_RESULTS` campaigns. Avoid combining it with geo location targeting in the same ad group, though the API doesn’t enforce either constraint at the schema level. Uses the [`TargetingDataUpdate`](../targetingdataupdate.md) `include`/`exclude` shape.

```json
"radius": {
  "include": [
    "CLOSE"
  ]
}
```

## Properties

- `include` ([string]): Radius values (`CLOSE`, `MEDIUM`, or `FAR`) restricting delivery to that proximity. Mutable.
- `exclude` ([string]): Has no effect. `radius` is include-only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingupdate/radius-data.dictionary)*