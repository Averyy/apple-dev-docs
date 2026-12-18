# minInterval

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The minimum time, in seconds, between consecutive reports that a server sends for this subscription.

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
@NSCopying
var minInterval: NSNumber { get set }
```

```objc
@property (nonatomic, copy) NSNumber * minInterval;
```

## Discussion

You can use this to rate-limit the subscription traffic. Any non-negative value is valid, including 0.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/mininterval)*