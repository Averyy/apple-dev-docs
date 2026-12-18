# updateNOC(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Updates an existing node operational certificate (NOC) on the device.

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
func updateNOC(with params: MTROperationalCredentialsClusterUpdateNOCParams, completion: @escaping @Sendable (MTROperationalCredentialsClusterNOCResponseParams?, (any Error)?) -> Void)
```

```swift
func updateNOC(with params: MTROperationalCredentialsClusterUpdateNOCParams) async throws -> MTROperationalCredentialsClusterNOCResponseParams
```

```objc
- (void) updateNOCWithParams:(MTROperationalCredentialsClusterUpdateNOCParams *) params completion:(void (^)(MTROperationalCredentialsClusterNOCResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTROperationalCredentialsClusterUpdateNOCParams`](../mtroperationalcredentialsclusterupdatenocparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROperationalCredentialsClusterNOCResponseParams`](../mtroperationalcredentialsclusternocresponseparams.md) parameter. A device that rejects the certificate reports that in the `statusCode` property of the response, so check `statusCode` to confirm that the device accepted it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteroperationalcredentials/updatenoc(with:completion:))*