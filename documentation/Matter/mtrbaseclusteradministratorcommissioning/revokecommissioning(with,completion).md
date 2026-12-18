# revokeCommissioning(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Instructs a node to revoke any active commissioning window.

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
func revokeCommissioning(with params: MTRAdministratorCommissioningClusterRevokeCommissioningParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func revokeCommissioning(with params: MTRAdministratorCommissioningClusterRevokeCommissioningParams?) async throws
```

```objc
- (void) revokeCommissioningWithParams:(MTRAdministratorCommissioningClusterRevokeCommissioningParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

As a current administrator, you use this command to instruct a node to revoke any active `OpenCommissioningWindow` or `OpenBasicCommissioningWindow` command.

## Parameters

- `params`: The parameters of the command, as an [`MTRAdministratorCommissioningClusterRevokeCommissioningParams`](../mtradministratorcommissioningclusterrevokecommissioningparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteradministratorcommissioning/revokecommissioning(with:completion:))*