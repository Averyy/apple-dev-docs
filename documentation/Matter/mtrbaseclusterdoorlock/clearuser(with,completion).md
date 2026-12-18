# clearUser(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Clears a user or all users.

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
func clearUser(with params: MTRDoorLockClusterClearUserParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func clearUser(with params: MTRDoorLockClusterClearUserParams) async throws
```

```objc
- (void) clearUserWithParams:(MTRDoorLockClusterClearUserParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterClearUserParams`](../mtrdoorlockclusterclearuserparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/clearuser(with:completion:))*