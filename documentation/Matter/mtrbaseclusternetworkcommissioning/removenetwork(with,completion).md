# removeNetwork(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Removes a network configuration on the network interface associated with the cluster instance.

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
func removeNetwork(with params: MTRNetworkCommissioningClusterRemoveNetworkParams, completion: @escaping @Sendable (MTRNetworkCommissioningClusterNetworkConfigResponseParams?, (any Error)?) -> Void)
```

```swift
func removeNetwork(with params: MTRNetworkCommissioningClusterRemoveNetworkParams) async throws -> MTRNetworkCommissioningClusterNetworkConfigResponseParams
```

```objc
- (void) removeNetworkWithParams:(MTRNetworkCommissioningClusterRemoveNetworkParams *) params completion:(void (^)(MTRNetworkCommissioningClusterNetworkConfigResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRNetworkCommissioningClusterRemoveNetworkParams`](../mtrnetworkcommissioningclusterremovenetworkparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRNetworkCommissioningClusterNetworkConfigResponseParams`](../mtrnetworkcommissioningclusternetworkconfigresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusternetworkcommissioning/removenetwork(with:completion:))*