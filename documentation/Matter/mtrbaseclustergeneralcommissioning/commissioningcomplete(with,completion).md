# commissioningComplete(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Indicates that the commissioning process is complete.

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
func commissioningComplete(with params: MTRGeneralCommissioningClusterCommissioningCompleteParams?, completion: @escaping @Sendable (MTRGeneralCommissioningClusterCommissioningCompleteResponseParams?, (any Error)?) -> Void)
```

```swift
func commissioningComplete(with params: MTRGeneralCommissioningClusterCommissioningCompleteParams?) async throws -> MTRGeneralCommissioningClusterCommissioningCompleteResponseParams
```

```objc
- (void) commissioningCompleteWithParams:(MTRGeneralCommissioningClusterCommissioningCompleteParams *) params completion:(void (^)(MTRGeneralCommissioningClusterCommissioningCompleteResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralCommissioningClusterCommissioningCompleteParams`](../mtrgeneralcommissioningclustercommissioningcompleteparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGeneralCommissioningClusterCommissioningCompleteResponseParams`](../mtrgeneralcommissioningclustercommissioningcompleteresponseparams.md) parameter. A device that rejects the command reports that in the `errorCode` property of the response, so check `errorCode` to confirm that the device completes commissioning.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneralcommissioning/commissioningcomplete(with:completion:))*