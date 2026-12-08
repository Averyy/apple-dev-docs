# controller(_:didRemoveCommissionableDevice:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Tells the delegate a previously discovered device is is no longer available.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
func controller(_ controller: MTRDeviceController, didRemoveCommissionableDevice device: MTRCommissionableBrowserResult)
```

```objc
- (void) controller:(MTRDeviceController *) controller didRemoveCommissionableDevice:(MTRCommissionableBrowserResult *) device;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissionablebrowserdelegate/controller(_:didremovecommissionabledevice:))*