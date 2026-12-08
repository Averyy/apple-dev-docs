# deviceConfigurationChanged(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

This is called when the MTRDevice object detects a change in the device configuration.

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
optional func deviceConfigurationChanged(_ device: MTRDevice)
```

```objc
- (void) deviceConfigurationChanged:(MTRDevice *) device;
```

## Discussion

Device configuration is the set of functionality implemented by the device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicedelegate/deviceconfigurationchanged(_:))*