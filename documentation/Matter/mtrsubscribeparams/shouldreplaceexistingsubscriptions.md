# shouldReplaceExistingSubscriptions

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Whether the subscribe should replace already-existing subscriptions.  The default value is YES.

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
var shouldReplaceExistingSubscriptions: Bool { get set }
```

```objc
@property (nonatomic, assign, getter=shouldReplaceExistingSubscriptions) BOOL replaceExistingSubscriptions;
```

## Discussion

If YES, the subscribe will cancel any existing subscriptions to the target node when it sets up the new one.

If NO, the subscribe will allow any previous subscriptions to remain.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/shouldreplaceexistingsubscriptions)*