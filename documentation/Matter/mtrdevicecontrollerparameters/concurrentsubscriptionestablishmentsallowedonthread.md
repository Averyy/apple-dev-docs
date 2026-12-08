# concurrentSubscriptionEstablishmentsAllowedOnThread

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Sets the maximum simultaneous subscription establishments that can be happening at one time for devices on Thread. This defaults to a large number.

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
var concurrentSubscriptionEstablishmentsAllowedOnThread: Int { get set }
```

```objc
@property (nonatomic, assign) NSUInteger concurrentSubscriptionEstablishmentsAllowedOnThread;
```

## Discussion

If this value is 0, the maximum subscription establishments allowed at a time will be set to 1.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerparameters/concurrentsubscriptionestablishmentsallowedonthread)*