# AdGroupTargetingUpdate.DeviceClass

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Device class targeting (for example, `IPHONE` or `IPAD`).

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AdGroupTargetingUpdate.DeviceClass
```

## Discussion

Applies to App Store campaigns. Uses the [`TargetingDataUpdate`](../targetingdataupdate.md) `include`/`exclude` shape.

```json
"deviceClass": {
  "include": [
    "IPHONE"
  ]
}
```

## Properties

- `include` ([string]): Device class values (`IPHONE` or `IPAD`) restricting delivery to those devices. Mutable.
- `exclude` ([string]): Has no effect. `deviceClass` is include-only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/adgrouptargetingupdate/deviceclass-data.dictionary)*