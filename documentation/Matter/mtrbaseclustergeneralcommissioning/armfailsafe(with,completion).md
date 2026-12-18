# armFailSafe(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Starts, extends, or cancels the fail-safe timer.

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
func armFailSafe(with params: MTRGeneralCommissioningClusterArmFailSafeParams, completion: @escaping @Sendable (MTRGeneralCommissioningClusterArmFailSafeResponseParams?, (any Error)?) -> Void)
```

```swift
func armFailSafe(with params: MTRGeneralCommissioningClusterArmFailSafeParams) async throws -> MTRGeneralCommissioningClusterArmFailSafeResponseParams
```

```objc
- (void) armFailSafeWithParams:(MTRGeneralCommissioningClusterArmFailSafeParams *) params completion:(void (^)(MTRGeneralCommissioningClusterArmFailSafeResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralCommissioningClusterArmFailSafeParams`](../mtrgeneralcommissioningclusterarmfailsafeparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGeneralCommissioningClusterArmFailSafeResponseParams`](../mtrgeneralcommissioningclusterarmfailsaferesponseparams.md) parameter. A device that rejects the command reports that in the `errorCode` property of the response, so check `errorCode` to confirm that the device accepted the change to the fail-safe timer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneralcommissioning/armfailsafe(with:completion:))*