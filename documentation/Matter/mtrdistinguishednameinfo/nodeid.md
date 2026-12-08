# nodeID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The Node ID contained in the DN, if any.  Will be non-nil for the subject of a valid node operational certificate.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
var nodeID: NSNumber? { get }
```

```objc
@property (readonly, nullable) NSNumber * nodeID;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdistinguishednameinfo/nodeid)*