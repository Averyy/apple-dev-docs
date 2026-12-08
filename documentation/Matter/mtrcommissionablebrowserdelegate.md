# MTRCommissionableBrowserDelegate

**Framework**: Matter  
**Kind**: protocol  
**Role**: Protocol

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
protocol MTRCommissionableBrowserDelegate : NSObjectProtocol
```

```objc
@protocol MTRCommissionableBrowserDelegate <NSObject>
```

## Topics

### Instance Methods
- [func controller(MTRDeviceController, didFindCommissionableDevice: MTRCommissionableBrowserResult)](./mtrcommissionablebrowserdelegate/controller%28_,didfindcommissionabledevice%29.md)
  Tells the delegate the commissionable manager discovered a device while scanning for devices.
- [func controller(MTRDeviceController, didRemoveCommissionableDevice: MTRCommissionableBrowserResult)](./mtrcommissionablebrowserdelegate/controller%28_,didremovecommissionabledevice%29.md)
  Tells the delegate a previously discovered device is is no longer available.

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissionablebrowserdelegate)*