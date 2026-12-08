# init(nodeID:deviceController:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Deprecated MTRDevice APIs.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use deviceWithNodeID:controller:

## Declaration

```swift
init(nodeID: UInt64, deviceController: MTRDeviceController)
```

```objc
+ (MTRDevice *) deviceWithNodeID:(uint64_t) nodeID deviceController:(MTRDeviceController *) deviceController;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/init(nodeid:devicecontroller:))*