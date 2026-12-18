# goToTiltPercentage(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the tilt position of the covering to a percentage.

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
func goToTiltPercentage(with params: MTRWindowCoveringClusterGoToTiltPercentageParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func goToTiltPercentage(with params: MTRWindowCoveringClusterGoToTiltPercentageParams) async throws
```

```objc
- (void) goToTiltPercentageWithParams:(MTRWindowCoveringClusterGoToTiltPercentageParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the covering to a tilt position, as a percentage of the distance between its open and closed limits.

## Parameters

- `params`: An [`MTRWindowCoveringClusterGoToTiltPercentageParams`](../mtrwindowcoveringclustergototiltpercentageparams.md) object that contains the command’s parameters, including the target tilt percentage.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/gototiltpercentage(with:completion:))*