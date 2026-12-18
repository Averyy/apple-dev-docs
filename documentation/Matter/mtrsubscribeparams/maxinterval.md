# maxInterval

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The suggested maximum time, in seconds, during which the server can send no reports at all for this subscription.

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
var maxInterval: NSNumber { get set }
```

```objc
@property (nonatomic, copy) NSNumber * maxInterval;
```

## Discussion

The value must be at least as large as `minInterval`. The server can select a larger `maxInterval` than this if it needs to (for example, to meet its power budget).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/maxinterval)*