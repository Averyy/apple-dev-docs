# lockDoor(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Locks the door.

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
func lockDoor(with params: MTRDoorLockClusterLockDoorParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func lockDoor(with params: MTRDoorLockClusterLockDoorParams?) async throws
```

```objc
- (void) lockDoorWithParams:(MTRDoorLockClusterLockDoorParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterLockDoorParams`](../mtrdoorlockclusterlockdoorparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/lockdoor(with:completion:))*