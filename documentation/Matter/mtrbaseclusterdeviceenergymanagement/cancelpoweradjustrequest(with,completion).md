# cancelPowerAdjustRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Cancels an ongoing power adjustment operation.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func cancelPowerAdjustRequest(with params: MTRDeviceEnergyManagementClusterCancelPowerAdjustRequestParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func cancelPowerAdjustRequest(with params: MTRDeviceEnergyManagementClusterCancelPowerAdjustRequestParams?) async throws
```

```objc
- (void) cancelPowerAdjustRequestWithParams:(MTRDeviceEnergyManagementClusterCancelPowerAdjustRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command cancels a power adjustment that you start with [`powerAdjustRequest(with:completion:)`](./poweradjustrequest%28with,completion%29.md).

## Parameters

- `params`: The parameters of the command, as an [`MTRDeviceEnergyManagementClusterCancelPowerAdjustRequestParams`](../mtrdeviceenergymanagementclustercancelpoweradjustrequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdeviceenergymanagement/cancelpoweradjustrequest(with:completion:))*