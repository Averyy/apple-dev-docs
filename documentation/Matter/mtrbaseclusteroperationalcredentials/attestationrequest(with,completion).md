# attestationRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Asks the node for its attestation information, signed over the nonce that you provide.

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
func attestationRequest(with params: MTROperationalCredentialsClusterAttestationRequestParams, completion: @escaping @Sendable (MTROperationalCredentialsClusterAttestationResponseParams?, (any Error)?) -> Void)
```

```swift
func attestationRequest(with params: MTROperationalCredentialsClusterAttestationRequestParams) async throws -> MTROperationalCredentialsClusterAttestationResponseParams
```

```objc
- (void) attestationRequestWithParams:(MTROperationalCredentialsClusterAttestationRequestParams *) params completion:(void (^)(MTROperationalCredentialsClusterAttestationResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTROperationalCredentialsClusterAttestationRequestParams`](../mtroperationalcredentialsclusterattestationrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROperationalCredentialsClusterAttestationResponseParams`](../mtroperationalcredentialsclusterattestationresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteroperationalcredentials/attestationrequest(with:completion:))*