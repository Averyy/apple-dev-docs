# shouldAssumeUnknownAttributesReportable

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

A Boolean value that determines whether the framework assumes that attributes with no known schema are reportable through subscriptions.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
var shouldAssumeUnknownAttributesReportable: Bool { get set }
```

```objc
@property (nonatomic, assign, getter=shouldAssumeUnknownAttributesReportable) BOOL assumeUnknownAttributesReportable;
```

## Discussion

Attributes without a known schema include vendor-specific attributes.

The default is `true`.

This setting is relevant only to some consumers of [`MTRReadParams`](../mtrreadparams.md), such as [`readAttribute(withEndpointID:clusterID:attributeID:params:)`](../mtrdevice/readattribute%28withendpointid,clusterid,attributeid,params%29.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrreadparams/shouldassumeunknownattributesreportable)*