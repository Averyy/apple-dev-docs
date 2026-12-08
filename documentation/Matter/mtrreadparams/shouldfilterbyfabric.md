# shouldFilterByFabric

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Whether the read/subscribe is fabric-filtered. The default is YES.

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
var shouldFilterByFabric: Bool { get set }
```

```objc
@property (nonatomic, assign, getter=shouldFilterByFabric) BOOL filterByFabric;
```

## Discussion

If YES, the read/subscribe is fabric-filtered and will only see things associated with the fabric of the reader/subscriber.

If NO, the read/subscribe is not fabric-filtered and will see all non-fabric-sensitive data for the given attribute path.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrreadparams/shouldfilterbyfabric)*