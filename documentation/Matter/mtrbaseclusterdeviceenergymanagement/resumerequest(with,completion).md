# resumeRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Cancels a pause and lets the operation resume earlier.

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
func resumeRequest(with params: MTRDeviceEnergyManagementClusterResumeRequestParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func resumeRequest(with params: MTRDeviceEnergyManagementClusterResumeRequestParams?) async throws
```

```objc
- (void) resumeRequestWithParams:(MTRDeviceEnergyManagementClusterResumeRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDeviceEnergyManagementClusterResumeRequestParams`](../mtrdeviceenergymanagementclusterresumerequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdeviceenergymanagement/resumerequest(with:completion:))*