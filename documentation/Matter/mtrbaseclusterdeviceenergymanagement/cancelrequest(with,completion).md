# cancelRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests cancellation of a previous forecast or start-time adjustment.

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
func cancelRequest(with params: MTRDeviceEnergyManagementClusterCancelRequestParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func cancelRequest(with params: MTRDeviceEnergyManagementClusterCancelRequestParams?) async throws
```

```objc
- (void) cancelRequestWithParams:(MTRDeviceEnergyManagementClusterCancelRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Cancels an adjustment request that you start with [`startTimeAdjustRequest(with:completion:)`](./starttimeadjustrequest%28with,completion%29.md), [`modifyForecastRequest(with:completion:)`](./modifyforecastrequest%28with,completion%29.md), or [`requestConstraintBasedForecast(with:completion:)`](./requestconstraintbasedforecast%28with,completion%29.md).

## Parameters

- `params`: The parameters of the command, as an [`MTRDeviceEnergyManagementClusterCancelRequestParams`](../mtrdeviceenergymanagementclustercancelrequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdeviceenergymanagement/cancelrequest(with:completion:))*