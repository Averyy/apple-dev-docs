# barrierControlStop(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Instructs the barrier to stop moving.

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
func barrierControlStop(with params: MTRBarrierControlClusterBarrierControlStopParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func barrierControlStop(with params: MTRBarrierControlClusterBarrierControlStopParams?) async throws
```

```objc
- (void) barrierControlStopWithParams:(MTRBarrierControlClusterBarrierControlStopParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRBarrierControlClusterBarrierControlStopParams`](../mtrbarriercontrolclusterbarriercontrolstopparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterbarriercontrol/barriercontrolstop(with:completion:))*