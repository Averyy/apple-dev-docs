# downOrClose(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Closes the covering to its fully closed position.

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
func downOrClose(with params: MTRWindowCoveringClusterDownOrCloseParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func downOrClose(with params: MTRWindowCoveringClusterDownOrCloseParams?) async throws
```

```objc
- (void) downOrCloseWithParams:(MTRWindowCoveringClusterDownOrCloseParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the lift and tilt of the covering to their installed closed limits.

## Parameters

- `params`: The parameters of the command, as an [`MTRWindowCoveringClusterDownOrCloseParams`](../mtrwindowcoveringclusterdownorcloseparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/downorclose(with:completion:))*