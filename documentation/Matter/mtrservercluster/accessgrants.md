# accessGrants

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The list of entities that are allowed to access this cluster instance.  This list is in addition to any endpoint-wide access grants that exist.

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
var accessGrants: [MTRAccessGrant] { get }
```

```objc
@property (atomic, copy, readonly) NSArray<MTRAccessGrant *> * accessGrants;
```

## Discussion

Defaults to empty list, which means no additional access grants.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrservercluster/accessgrants)*