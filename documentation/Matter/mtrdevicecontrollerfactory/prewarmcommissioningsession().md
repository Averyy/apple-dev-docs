# preWarmCommissioningSession()

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

If possible, pre-warm the Matter stack for setting up a commissioning session.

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
func preWarmCommissioningSession()
```

```objc
- (void) preWarmCommissioningSession;
```

## Discussion

This may be called before -[MTRDeviceController setupCommissioningSessionWithPayload:] if it is known that a commissioning attempt will soon take place, but the commissioning payload is not known yet.

The controller factory must be running for pre-warming to take place.  Pre-warming can take place before any controllers are started.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerfactory/prewarmcommissioningsession())*