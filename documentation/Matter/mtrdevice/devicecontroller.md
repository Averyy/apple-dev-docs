# deviceController

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The controller this device was created for.  May return nil if that controller has been shut down.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
var deviceController: MTRDeviceController? { get }
```

```objc
@property (nonatomic, readonly, nullable) MTRDeviceController * deviceController;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/devicecontroller)*