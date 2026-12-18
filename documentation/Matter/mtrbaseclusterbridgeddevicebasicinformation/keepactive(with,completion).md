# keepActive(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests that a bridged device stay active for a given duration the next time it becomes active.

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
func keepActive(with params: MTRBridgedDeviceBasicInformationClusterKeepActiveParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func keepActive(with params: MTRBridgedDeviceBasicInformationClusterKeepActiveParams) async throws
```

```objc
- (void) keepActiveWithParams:(MTRBridgedDeviceBasicInformationClusterKeepActiveParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The server attempts to keep the bridged device active for the duration that the command specifies, when the device is next active.

## Parameters

- `params`: The parameters of the command, as an [`MTRBridgedDeviceBasicInformationClusterKeepActiveParams`](../mtrbridgeddevicebasicinformationclusterkeepactiveparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterbridgeddevicebasicinformation/keepactive(with:completion:))*