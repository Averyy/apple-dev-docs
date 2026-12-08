# controller(_:statusUpdate:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notify the delegate when commissioning status gets updated.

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
optional func controller(_ controller: MTRDeviceController, statusUpdate status: MTRCommissioningStatus)
```

```objc
- (void) controller:(MTRDeviceController *) controller statusUpdate:(MTRCommissioningStatus) status;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerdelegate/controller(_:statusupdate:))*