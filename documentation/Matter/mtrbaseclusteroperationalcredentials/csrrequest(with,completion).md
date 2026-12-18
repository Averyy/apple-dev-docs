# csrRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Asks the node for a certificate signing request (CSR).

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
func csrRequest(with params: MTROperationalCredentialsClusterCSRRequestParams, completion: @escaping @Sendable (MTROperationalCredentialsClusterCSRResponseParams?, (any Error)?) -> Void)
```

```swift
func csrRequest(with params: MTROperationalCredentialsClusterCSRRequestParams) async throws -> MTROperationalCredentialsClusterCSRResponseParams
```

```objc
- (void) CSRRequestWithParams:(MTROperationalCredentialsClusterCSRRequestParams *) params completion:(void (^)(MTROperationalCredentialsClusterCSRResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTROperationalCredentialsClusterCSRRequestParams`](../mtroperationalcredentialsclustercsrrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROperationalCredentialsClusterCSRResponseParams`](../mtroperationalcredentialsclustercsrresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteroperationalcredentials/csrrequest(with:completion:))*