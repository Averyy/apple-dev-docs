# controller(_:commissioningSessionEstablishmentDone:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notify the delegate when a commissioning session is established or the establishment has errored out.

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
optional func controller(_ controller: MTRDeviceController, commissioningSessionEstablishmentDone error: (any Error)?)
```

```objc
- (void) controller:(MTRDeviceController *) controller commissioningSessionEstablishmentDone:(NSError *) error;
```

## Mentions

- [Onboarding a Matter device](../onboarding-a-matter-device.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerdelegate/controller(_:commissioningsessionestablishmentdone:))*