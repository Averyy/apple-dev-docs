# unlockWithTimeout(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Unlocks the door, then relocks it automatically after the time in the timeout field elapses.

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
func unlockWithTimeout(with params: MTRDoorLockClusterUnlockWithTimeoutParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func unlockWithTimeout(with params: MTRDoorLockClusterUnlockWithTimeoutParams) async throws
```

```objc
- (void) unlockWithTimeoutWithParams:(MTRDoorLockClusterUnlockWithTimeoutParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterUnlockWithTimeoutParams`](../mtrdoorlockclusterunlockwithtimeoutparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/unlockwithtimeout(with:completion:))*