# colorLoopSet(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Starts, stops, or configures a color loop that cycles the light through its range of hues.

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
func colorLoopSet(with params: MTRColorControlClusterColorLoopSetParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func colorLoopSet(with params: MTRColorControlClusterColorLoopSetParams) async throws
```

```objc
- (void) colorLoopSetWithParams:(MTRColorControlClusterColorLoopSetParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRColorControlClusterColorLoopSetParams`](../mtrcolorcontrolclustercolorloopsetparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/colorloopset(with:completion:))*