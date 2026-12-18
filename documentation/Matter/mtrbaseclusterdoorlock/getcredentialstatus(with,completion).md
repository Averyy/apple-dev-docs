# getCredentialStatus(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Retrieves the status of a credential, such as a PIN, a radio-frequency identification (RFID) tag, or a fingerprint, by index.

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
func getCredentialStatus(with params: MTRDoorLockClusterGetCredentialStatusParams, completion: @escaping @Sendable (MTRDoorLockClusterGetCredentialStatusResponseParams?, (any Error)?) -> Void)
```

```swift
func credentialStatus(with params: MTRDoorLockClusterGetCredentialStatusParams) async throws -> MTRDoorLockClusterGetCredentialStatusResponseParams
```

```objc
- (void) getCredentialStatusWithParams:(MTRDoorLockClusterGetCredentialStatusParams *) params completion:(void (^)(MTRDoorLockClusterGetCredentialStatusResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterGetCredentialStatusParams`](../mtrdoorlockclustergetcredentialstatusparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRDoorLockClusterGetCredentialStatusResponseParams`](../mtrdoorlockclustergetcredentialstatusresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/getcredentialstatus(with:completion:))*