# openBasicCommissioningWindow(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Instructs a node to enter commissioning mode using the basic commissioning method.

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
func openBasicCommissioningWindow(with params: MTRAdministratorCommissioningClusterOpenBasicCommissioningWindowParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func openBasicCommissioningWindow(with params: MTRAdministratorCommissioningClusterOpenBasicCommissioningWindowParams) async throws
```

```objc
- (void) openBasicCommissioningWindowWithParams:(MTRAdministratorCommissioningClusterOpenBasicCommissioningWindowParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

A current administrator can use this command to instruct a node to enter commissioning mode, if the node supports the basic commissioning method.

## Parameters

- `params`: The parameters of the command, as an [`MTRAdministratorCommissioningClusterOpenBasicCommissioningWindowParams`](../mtradministratorcommissioningclusteropenbasiccommissioningwindowparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteradministratorcommissioning/openbasiccommissioningwindow(with:completion:))*