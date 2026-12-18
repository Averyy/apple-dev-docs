# startAction(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Triggers the commencement of an action.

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
func startAction(with params: MTRActionsClusterStartActionParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func startAction(with params: MTRActionsClusterStartActionParams) async throws
```

```objc
- (void) startActionWithParams:(MTRActionsClusterStartActionParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRActionsClusterStartActionParams`](../mtractionsclusterstartactionparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteractions/startaction(with:completion:))*