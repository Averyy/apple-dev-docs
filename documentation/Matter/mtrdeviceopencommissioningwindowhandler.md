# MTRDeviceOpenCommissioningWindowHandler

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

Handler for openCommissioningWindowWithSetupPasscode.

**Availability**:
- iOS 16.2+
- iPadOS 16.2+
- Mac Catalyst 16.2+
- macOS 13.1+
- tvOS 16.2+
- visionOS 1.0+
- watchOS 9.2+

## Declaration

```swift
typealias MTRDeviceOpenCommissioningWindowHandler = (MTRSetupPayload?, (any Error)?) -> Void
```

```c
typedef void (^)(MTRSetupPayload *, NSError *) MTRDeviceOpenCommissioningWindowHandler;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceopencommissioningwindowhandler)*