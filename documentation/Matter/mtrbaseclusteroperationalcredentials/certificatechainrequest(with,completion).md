# certificateChainRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests a certificate from the device attestation certificate chain.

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
func certificateChainRequest(with params: MTROperationalCredentialsClusterCertificateChainRequestParams, completion: @escaping @Sendable (MTROperationalCredentialsClusterCertificateChainResponseParams?, (any Error)?) -> Void)
```

```swift
func certificateChainRequest(with params: MTROperationalCredentialsClusterCertificateChainRequestParams) async throws -> MTROperationalCredentialsClusterCertificateChainResponseParams
```

```objc
- (void) certificateChainRequestWithParams:(MTROperationalCredentialsClusterCertificateChainRequestParams *) params completion:(void (^)(MTROperationalCredentialsClusterCertificateChainResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTROperationalCredentialsClusterCertificateChainRequestParams`](../mtroperationalcredentialsclustercertificatechainrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROperationalCredentialsClusterCertificateChainResponseParams`](../mtroperationalcredentialsclustercertificatechainresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteroperationalcredentials/certificatechainrequest(with:completion:))*