# pause(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Pauses the operation.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
func pause(with params: MTROperationalStateClusterPauseParams?, completion: @escaping @Sendable (MTROperationalStateClusterOperationalCommandResponseParams?, (any Error)?) -> Void)
```

```swift
func pause(with params: MTROperationalStateClusterPauseParams?) async throws -> MTROperationalStateClusterOperationalCommandResponseParams
```

```objc
- (void) pauseWithParams:(MTROperationalStateClusterPauseParams *) params completion:(void (^)(MTROperationalStateClusterOperationalCommandResponseParams *data, NSError *error)) completion;
```

## Discussion

A device supports this command only if it can pause its operation remotely.

## Parameters

- `params`: The parameters of the command, as an [`MTROperationalStateClusterPauseParams`](../mtroperationalstateclusterpauseparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROperationalStateClusterOperationalCommandResponseParams`](../mtroperationalstateclusteroperationalcommandresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteroperationalstate/pause(with:completion:))*