# init(parameters:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initialize a device controller with the provided parameters.  This will:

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
init(parameters: MTRDeviceControllerAbstractParameters) throws
```

```objc
- (MTRDeviceController *) initWithParameters:(MTRDeviceControllerAbstractParameters *) parameters error:(NSError **) error;
```

## Discussion

1. Auto-start the MTRDeviceControllerFactory in storage-per-controller mode if it has not already been started.
2. Return nil or a running controller.

Once this returns non-nil, it’s the caller’s responsibility to call shutdown on the controller to avoid leaking it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/init(parameters:))*