# stopMotion(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Stops any lift or tilt movement in progress.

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
func stopMotion(with params: MTRWindowCoveringClusterStopMotionParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func stopMotion(with params: MTRWindowCoveringClusterStopMotionParams?) async throws
```

```objc
- (void) stopMotionWithParams:(MTRWindowCoveringClusterStopMotionParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command stops any adjustment that an open, close, or go-to command starts.

## Parameters

- `params`: The parameters of the command, as an [`MTRWindowCoveringClusterStopMotionParams`](../mtrwindowcoveringclusterstopmotionparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/stopmotion(with:completion:))*