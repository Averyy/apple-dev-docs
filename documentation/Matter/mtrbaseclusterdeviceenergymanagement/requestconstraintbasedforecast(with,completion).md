# requestConstraintBasedForecast(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Asks the appliance to recompute its forecast using power and time constraints.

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
func requestConstraintBasedForecast(with params: MTRDeviceEnergyManagementClusterRequestConstraintBasedForecastParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func requestConstraintBasedForecast(with params: MTRDeviceEnergyManagementClusterRequestConstraintBasedForecastParams) async throws
```

```objc
- (void) requestConstraintBasedForecastWithParams:(MTRDeviceEnergyManagementClusterRequestConstraintBasedForecastParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDeviceEnergyManagementClusterRequestConstraintBasedForecastParams`](../mtrdeviceenergymanagementclusterrequestconstraintbasedforecastparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdeviceenergymanagement/requestconstraintbasedforecast(with:completion:))*