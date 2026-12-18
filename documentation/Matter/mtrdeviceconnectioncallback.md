# MTRDeviceConnectionCallback

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that receives the connected device or an error when a controller connects to a device.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRBaseDevice deviceWithNodeID

## Declaration

```swift
typealias MTRDeviceConnectionCallback = (MTRBaseDevice?, (any Error)?) -> Void
```

```c
typedef void (^)(MTRBaseDevice *, NSError *) MTRDeviceConnectionCallback;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceconnectioncallback)*