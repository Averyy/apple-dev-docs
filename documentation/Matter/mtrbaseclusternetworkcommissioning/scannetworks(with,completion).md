# scanNetworks(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Scans for available networks on the network interface associated with the cluster instance.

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
func scanNetworks(with params: MTRNetworkCommissioningClusterScanNetworksParams?, completion: @escaping @Sendable (MTRNetworkCommissioningClusterScanNetworksResponseParams?, (any Error)?) -> Void)
```

```swift
func scanNetworks(with params: MTRNetworkCommissioningClusterScanNetworksParams?) async throws -> MTRNetworkCommissioningClusterScanNetworksResponseParams
```

```objc
- (void) scanNetworksWithParams:(MTRNetworkCommissioningClusterScanNetworksParams *) params completion:(void (^)(MTRNetworkCommissioningClusterScanNetworksResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRNetworkCommissioningClusterScanNetworksParams`](../mtrnetworkcommissioningclusterscannetworksparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRNetworkCommissioningClusterScanNetworksResponseParams`](../mtrnetworkcommissioningclusterscannetworksresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusternetworkcommissioning/scannetworks(with:completion:))*