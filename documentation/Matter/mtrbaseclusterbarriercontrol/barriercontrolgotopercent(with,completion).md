# barrierControlGoToPercent(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Instructs the barrier to move to a specified percent-open position.

**Availability**:
- iOS 16.4+ - Deprecated in 18.2
- iPadOS 16.4+ - Deprecated in 18.2
- Mac Catalyst 16.4+ - Deprecated in 18.2
- macOS 13.3+ - Deprecated in 15.2
- tvOS 16.4+ - Deprecated in 18.2
- visionOS 1.0+ - Deprecated in 2.2
- watchOS 9.4+ - Deprecated in 11.2

> **Deprecated**: This command is deprecated

## Declaration

```swift
func barrierControlGoToPercent(with params: MTRBarrierControlClusterBarrierControlGoToPercentParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func barrierControlGoToPercent(with params: MTRBarrierControlClusterBarrierControlGoToPercentParams) async throws
```

```objc
- (void) barrierControlGoToPercentWithParams:(MTRBarrierControlClusterBarrierControlGoToPercentParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRBarrierControlClusterBarrierControlGoToPercentParams`](../mtrbarriercontrolclusterbarriercontrolgotopercentparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterbarriercontrol/barriercontrolgotopercent(with:completion:))*