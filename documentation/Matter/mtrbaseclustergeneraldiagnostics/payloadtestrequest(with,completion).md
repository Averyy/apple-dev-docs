# payloadTestRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Generates a response of a given size, for validating command handling and encoding limits.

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
func payloadTestRequest(with params: MTRGeneralDiagnosticsClusterPayloadTestRequestParams, completion: @escaping @Sendable (MTRGeneralDiagnosticsClusterPayloadTestResponseParams?, (any Error)?) -> Void)
```

```swift
func payloadTestRequest(with params: MTRGeneralDiagnosticsClusterPayloadTestRequestParams) async throws -> MTRGeneralDiagnosticsClusterPayloadTestResponseParams
```

```objc
- (void) payloadTestRequestWithParams:(MTRGeneralDiagnosticsClusterPayloadTestRequestParams *) params completion:(void (^)(MTRGeneralDiagnosticsClusterPayloadTestResponseParams *data, NSError *error)) completion;
```

## Discussion

Provides a means for certification tests, or a manufacturer’s internal tests, to validate particular command handling and encoding constraints.

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralDiagnosticsClusterPayloadTestRequestParams`](../mtrgeneraldiagnosticsclusterpayloadtestrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGeneralDiagnosticsClusterPayloadTestResponseParams`](../mtrgeneraldiagnosticsclusterpayloadtestresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneraldiagnostics/payloadtestrequest(with:completion:))*