# init(nodeID:controller:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Get an MTRDevice object representing a device with a specific node ID associated with a specific controller.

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
init(nodeID: NSNumber, controller: MTRDeviceController)
```

```objc
+ (MTRDevice *) deviceWithNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller;
```

## Discussion

MTRDevice objects are stateful, and callers should hold on to the MTRDevice while they are using it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/init(nodeid:controller:))*