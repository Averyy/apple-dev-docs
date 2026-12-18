# goToLiftValue(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the lift position of the covering to an absolute value.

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
func goToLiftValue(with params: MTRWindowCoveringClusterGoToLiftValueParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func goToLiftValue(with params: MTRWindowCoveringClusterGoToLiftValueParams) async throws
```

```objc
- (void) goToLiftValueWithParams:(MTRWindowCoveringClusterGoToLiftValueParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the covering to an absolute lift position.

## Parameters

- `params`: An [`MTRWindowCoveringClusterGoToLiftValueParams`](../mtrwindowcoveringclustergotoliftvalueparams.md) object that contains the command’s parameters, including the target lift value.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwindowcovering/gotoliftvalue(with:completion:))*