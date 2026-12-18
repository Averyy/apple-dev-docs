# keySetWrite(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Lets an administrator set the state of the specified group key set, including atomically updating the state of all epoch keys.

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
func keySetWrite(with params: MTRGroupKeyManagementClusterKeySetWriteParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func keySetWrite(with params: MTRGroupKeyManagementClusterKeySetWriteParams) async throws
```

```objc
- (void) keySetWriteWithParams:(MTRGroupKeyManagementClusterKeySetWriteParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRGroupKeyManagementClusterKeySetWriteParams`](../mtrgroupkeymanagementclusterkeysetwriteparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergroupkeymanagement/keysetwrite(with:completion:))*