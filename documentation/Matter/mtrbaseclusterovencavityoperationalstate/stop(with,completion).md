# stop(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Stops the operation.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func stop(with params: MTROvenCavityOperationalStateClusterStopParams?, completion: @escaping @Sendable (MTROvenCavityOperationalStateClusterOperationalCommandResponseParams?, (any Error)?) -> Void)
```

```swift
func stop(with params: MTROvenCavityOperationalStateClusterStopParams?) async throws -> MTROvenCavityOperationalStateClusterOperationalCommandResponseParams
```

```objc
- (void) stopWithParams:(MTROvenCavityOperationalStateClusterStopParams *) params completion:(void (^)(MTROvenCavityOperationalStateClusterOperationalCommandResponseParams *data, NSError *error)) completion;
```

## Discussion

Devices that support stopping the operation remotely support this command.

## Parameters

- `params`: The parameters of the command, as an [`MTROvenCavityOperationalStateClusterStopParams`](../mtrovencavityoperationalstateclusterstopparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROvenCavityOperationalStateClusterOperationalCommandResponseParams`](../mtrovencavityoperationalstateclusteroperationalcommandresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterovencavityoperationalstate/stop(with:completion:))*