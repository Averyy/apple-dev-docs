# addOrUpdateWiFiNetwork(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adds or updates a Wi-Fi network configuration.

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
func addOrUpdateWiFiNetwork(with params: MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams, completion: @escaping @Sendable (MTRNetworkCommissioningClusterNetworkConfigResponseParams?, (any Error)?) -> Void)
```

```swift
func addOrUpdateWiFiNetwork(with params: MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams) async throws -> MTRNetworkCommissioningClusterNetworkConfigResponseParams
```

```objc
- (void) addOrUpdateWiFiNetworkWithParams:(MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams *) params completion:(void (^)(MTRNetworkCommissioningClusterNetworkConfigResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams`](../mtrnetworkcommissioningclusteraddorupdatewifinetworkparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRNetworkCommissioningClusterNetworkConfigResponseParams`](../mtrnetworkcommissioningclusternetworkconfigresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusternetworkcommissioning/addorupdatewifinetwork(with:completion:))*