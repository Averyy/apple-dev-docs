# addNetwork(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adds a Thread network to the directory, using the operational dataset you supply.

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
func addNetwork(with params: MTRThreadNetworkDirectoryClusterAddNetworkParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func addNetwork(with params: MTRThreadNetworkDirectoryClusterAddNetworkParams) async throws
```

```objc
- (void) addNetworkWithParams:(MTRThreadNetworkDirectoryClusterAddNetworkParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Adds an entry to the `ThreadNetworks` attribute with the specified Thread operational dataset.

## Parameters

- `params`: The parameters of the command, as an [`MTRThreadNetworkDirectoryClusterAddNetworkParams`](../mtrthreadnetworkdirectoryclusteraddnetworkparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthreadnetworkdirectory/addnetwork(with:completion:))*