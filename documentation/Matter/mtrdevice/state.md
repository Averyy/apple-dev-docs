# state

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The current state of the device.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
var state: MTRDeviceState { get }
```

```objc
@property (nonatomic, readonly) MTRDeviceState state;
```

## Discussion

The three states: MTRDeviceStateUnknown Unable to determine the state of the device at the moment.

MTRDeviceStateReachable Communication with the device is expected to succeed.

MTRDeviceStateUnreachable The device is currently unreachable.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/state)*