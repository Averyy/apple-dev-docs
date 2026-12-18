# instantAction(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Triggers an instantaneous action.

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
func instantAction(with params: MTRActionsClusterInstantActionParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func instantAction(with params: MTRActionsClusterInstantActionParams) async throws
```

```objc
- (void) instantActionWithParams:(MTRActionsClusterInstantActionParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRActionsClusterInstantActionParams`](../mtractionsclusterinstantactionparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteractions/instantaction(with:completion:))*