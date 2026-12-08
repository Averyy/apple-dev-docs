# controller(_:commissioningComplete:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notify the delegate when commissioning is completed.

**Availability**:
- iOS 16.4+ - Deprecated in 17.0
- iPadOS 16.4+ - Deprecated in 17.0
- Mac Catalyst 16.4+ - Deprecated in 17.0
- macOS 13.3+ - Deprecated in 14.0
- tvOS 16.4+ - Deprecated in 17.0
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.4+ - Deprecated in 10.0

## Declaration

```swift
optional func controller(_ controller: MTRDeviceController, commissioningComplete error: (any Error)?)
```

```objc
- (void) controller:(MTRDeviceController *) controller commissioningComplete:(NSError *) error;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerdelegate/controller(_:commissioningcomplete:))*