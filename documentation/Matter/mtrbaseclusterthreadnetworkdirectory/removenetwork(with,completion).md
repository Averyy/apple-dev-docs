# removeNetwork(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Removes the Thread network with a given extended personal area network (PAN) ID from the directory.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func removeNetwork(with params: MTRThreadNetworkDirectoryClusterRemoveNetworkParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func removeNetwork(with params: MTRThreadNetworkDirectoryClusterRemoveNetworkParams) async throws
```

```objc
- (void) removeNetworkWithParams:(MTRThreadNetworkDirectoryClusterRemoveNetworkParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Removes the entry from the `ThreadNetworks` attribute.

## Parameters

- `params`: The parameters of the command, as an [`MTRThreadNetworkDirectoryClusterRemoveNetworkParams`](../mtrthreadnetworkdirectoryclusterremovenetworkparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthreadnetworkdirectory/removenetwork(with:completion:))*