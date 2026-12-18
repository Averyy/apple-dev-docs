# changeToMode(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Changes the current mode, or responds with an error if the node does not support the requested mode.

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
func changeToMode(with params: MTRModeSelectClusterChangeToModeParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func changeToMode(with params: MTRModeSelectClusterChangeToModeParams) async throws
```

```objc
- (void) changeToModeWithParams:(MTRModeSelectClusterChangeToModeParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

If the `NewMode` field indicates a valid mode transition within the supported list, the server sets the `CurrentMode` attribute to the `NewMode` value. Otherwise, the server responds with an `INVALID_COMMAND` status response.

## Parameters

- `params`: The parameters of the command, as an [`MTRModeSelectClusterChangeToModeParams`](../mtrmodeselectclusterchangetomodeparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermodeselect/changetomode(with:completion:))*