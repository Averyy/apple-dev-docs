# openWindow(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Instructs a node to enter commissioning mode at the request of a current administrator.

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
func openWindow(with params: MTRAdministratorCommissioningClusterOpenCommissioningWindowParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func openWindow(with params: MTRAdministratorCommissioningClusterOpenCommissioningWindowParams) async throws
```

```objc
- (void) openCommissioningWindowWithParams:(MTRAdministratorCommissioningClusterOpenCommissioningWindowParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRAdministratorCommissioningClusterOpenCommissioningWindowParams`](../mtradministratorcommissioningclusteropencommissioningwindowparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteradministratorcommissioning/openwindow(with:completion:))*