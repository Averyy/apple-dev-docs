# setCredentialWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets a credential in the lock for a new user, an existing user, or the programming user.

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
func setCredentialWith(_ params: MTRDoorLockClusterSetCredentialParams, completion: @escaping @Sendable (MTRDoorLockClusterSetCredentialResponseParams?, (any Error)?) -> Void)
```

```swift
func setCredentialWith(_ params: MTRDoorLockClusterSetCredentialParams) async throws -> MTRDoorLockClusterSetCredentialResponseParams
```

```objc
- (void) setCredentialWithParams:(MTRDoorLockClusterSetCredentialParams *) params completion:(void (^)(MTRDoorLockClusterSetCredentialResponseParams *data, NSError *error)) completion;
```

## Discussion

The credential can be a PIN, a radio-frequency identification (RFID) tag, or a fingerprint. The command can also set a credential for the `ProgrammingUser`.

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterSetCredentialParams`](../mtrdoorlockclustersetcredentialparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRDoorLockClusterSetCredentialResponseParams`](../mtrdoorlockclustersetcredentialresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/setcredentialwith(_:completion:))*