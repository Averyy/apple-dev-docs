# startTimeAdjustRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adjusts the start time of a forecast sequence that is not yet running.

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
func startTimeAdjustRequest(with params: MTRDeviceEnergyManagementClusterStartTimeAdjustRequestParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func startTimeAdjustRequest(with params: MTRDeviceEnergyManagementClusterStartTimeAdjustRequestParams) async throws
```

```objc
- (void) startTimeAdjustRequestWithParams:(MTRDeviceEnergyManagementClusterStartTimeAdjustRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command applies to a forecast sequence whose start time is still in the future.

## Parameters

- `params`: The parameters of the command, as an [`MTRDeviceEnergyManagementClusterStartTimeAdjustRequestParams`](../mtrdeviceenergymanagementclusterstarttimeadjustrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdeviceenergymanagement/starttimeadjustrequest(with:completion:))*