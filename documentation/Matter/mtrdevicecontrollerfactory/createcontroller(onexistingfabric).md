# createController(onExistingFabric:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Create a MTRDeviceController on an existing fabric.  Returns nil on failure.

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
func createController(onExistingFabric startupParams: MTRDeviceControllerStartupParams) throws -> MTRDeviceController
```

```objc
- (MTRDeviceController *) createControllerOnExistingFabric:(MTRDeviceControllerStartupParams *) startupParams error:(NSError **) error;
```

## Mentions

- [Onboarding a Matter device](../onboarding-a-matter-device.md)

## Discussion

This method will fail if there is no such fabric or if there is already a controller started for that fabric.

The fabric is identified by the root public key and fabric id in the startupParams.

This method can only be used if the factory was initialized with storage. When using per-controller storage, use [MTRDeviceController initWithParameters:error:].


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerfactory/createcontroller(onexistingfabric:))*