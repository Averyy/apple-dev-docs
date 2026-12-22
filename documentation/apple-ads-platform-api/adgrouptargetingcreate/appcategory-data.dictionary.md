# AdGroupTargetingCreate.AppCategory

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

App category targeting based on App Store categories, with include and exclude support.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingCreate.AppCategory
```

## Discussion

The `appCategory` field is one of only two `AdGroupTargeting` dimensions that support both `include` and `exclude`. Used with App Store campaigns. Uses the [`TargetingDataCreate`](../targetingdatacreate.md) `include`/`exclude` shape.

```json
"appCategory": {
  "include": [
    "100"
  ]
}
```

```json
"appCategory": {
  "exclude": [
    "100"
  ]
}
```

## Properties

- `include` ([string]): App Store category IDs to target. `100` targets the same category as the promoted app. Mutable.
- `exclude` ([string]): App Store category IDs to exclude. `100` excludes the same category as the promoted app. Mutable.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingcreate/appcategory-data.dictionary)*