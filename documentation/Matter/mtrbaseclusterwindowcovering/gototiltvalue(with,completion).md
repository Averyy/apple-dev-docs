# goToTiltValue(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the tilt position of the covering to an absolute value.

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
func goToTiltValue(with params: MTRWindowCoveringClusterGoToTiltValueParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func goToTiltValue(with params: MTRWindowCoveringClusterGoToTiltValueParams) async throws
```

```objc
- (void) goToTiltValueWithParams:(MTRWindowCoveringClusterGoToTiltValueParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the covering to an absolute tilt position.

## Parameters

- `params`: An [`MTRWindowCoveringClusterGoToTiltValueParams`](../mtrwindowcoveringclustergototiltvalueparams.md) object that contains the command’s parameters, including the target tilt value.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/gototiltvalue(with:completion:))*