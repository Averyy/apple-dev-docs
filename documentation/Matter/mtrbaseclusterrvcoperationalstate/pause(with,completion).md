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
func pause(with params: MTRRVCOperationalStateClusterPauseParams?, completion: @escaping @Sendable (MTRRVCOperationalStateClusterOperationalCommandResponseParams?, (any Error)?) -> Void)
```

```swift
func pause(with params: MTRRVCOperationalStateClusterPauseParams?) async throws -> MTRRVCOperationalStateClusterOperationalCommandResponseParams
```

```objc
- (void) pauseWithParams:(MTRRVCOperationalStateClusterPauseParams *) params completion:(void (^)(MTRRVCOperationalStateClusterOperationalCommandResponseParams *data, NSError *error)) completion;
```

## Discussion

Devices that support pausing the operation remotely support this command.

## Parameters

- `params`: The parameters of the command, as an [`MTRRVCOperationalStateClusterPauseParams`](../mtrrvcoperationalstateclusterpauseparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRRVCOperationalStateClusterOperationalCommandResponseParams`](../mtrrvcoperationalstateclusteroperationalcommandresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterrvcoperationalstate/pause(with:completion:))*