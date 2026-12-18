# atomicRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Begins, commits, or cancels an atomic write.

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
func atomicRequest(with params: MTRThermostatClusterAtomicRequestParams, completion: @escaping @Sendable (MTRThermostatClusterAtomicResponseParams?, (any Error)?) -> Void)
```

```swift
func atomicRequest(with params: MTRThermostatClusterAtomicRequestParams) async throws -> MTRThermostatClusterAtomicResponseParams
```

```objc
- (void) atomicRequestWithParams:(MTRThermostatClusterAtomicRequestParams *) params completion:(void (^)(MTRThermostatClusterAtomicResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRThermostatClusterAtomicRequestParams`](../mtrthermostatclusteratomicrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRThermostatClusterAtomicResponseParams`](../mtrthermostatclusteratomicresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthermostat/atomicrequest(with:completion:))*