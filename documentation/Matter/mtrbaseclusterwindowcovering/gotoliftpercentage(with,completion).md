# goToLiftPercentage(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the lift position of the covering to a percentage.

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
func goToLiftPercentage(with params: MTRWindowCoveringClusterGoToLiftPercentageParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func goToLiftPercentage(with params: MTRWindowCoveringClusterGoToLiftPercentageParams) async throws
```

```objc
- (void) goToLiftPercentageWithParams:(MTRWindowCoveringClusterGoToLiftPercentageParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the covering to a lift position, as a percentage of the distance between its open and closed limits.

## Parameters

- `params`: An [`MTRWindowCoveringClusterGoToLiftPercentageParams`](../mtrwindowcoveringclustergotoliftpercentageparams.md) object that contains the command’s parameters, including the target lift percentage.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/gotoliftpercentage(with:completion:))*