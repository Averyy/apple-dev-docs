# shouldResubscribeAutomatically

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Whether the subscription should automatically try to re-establish if it drops.  The default value is YES.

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
var shouldResubscribeAutomatically: Bool { get set }
```

```objc
@property (nonatomic, assign, getter=shouldResubscribeAutomatically) BOOL resubscribeAutomatically;
```

## Discussion

If NO, loss of subscription will simply lead to an error report.  Some subscription APIs do not support this value.

If YES, loss of subscription will lead to an automatic resubscription attempt.  If this succeeds, the subscriptionEstablished callback will be called again.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/shouldresubscribeautomatically)*