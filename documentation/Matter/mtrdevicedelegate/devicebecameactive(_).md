# deviceBecameActive(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notifies delegate the device is currently actively communicating.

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
optional func deviceBecameActive(_ device: MTRDevice)
```

```objc
- (void) deviceBecameActive:(MTRDevice *) device;
```

## Discussion

This can be used as a hint that now is a good time to send commands to the device, especially if the device is sleepy and might not be active very often.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicedelegate/devicebecameactive(_:))*