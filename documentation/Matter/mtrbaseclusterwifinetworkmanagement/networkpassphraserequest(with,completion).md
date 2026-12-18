# networkPassphraseRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests the passphrase or pre-shared key (PSK) for the Wi-Fi network this device provides.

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
func networkPassphraseRequest(with params: MTRWiFiNetworkManagementClusterNetworkPassphraseRequestParams?, completion: @escaping @Sendable (MTRWiFiNetworkManagementClusterNetworkPassphraseResponseParams?, (any Error)?) -> Void)
```

```swift
func networkPassphraseRequest(with params: MTRWiFiNetworkManagementClusterNetworkPassphraseRequestParams?) async throws -> MTRWiFiNetworkManagementClusterNetworkPassphraseResponseParams
```

```objc
- (void) networkPassphraseRequestWithParams:(MTRWiFiNetworkManagementClusterNetworkPassphraseRequestParams *) params completion:(void (^)(MTRWiFiNetworkManagementClusterNetworkPassphraseResponseParams *data, NSError *error)) completion;
```

## Discussion

The response contains the current WPA-Personal passphrase or PSK associated with the Wi-Fi network.

> ❗ **Important**: Store the passphrase or PSK in iCloud Keychain.

## Parameters

- `params`: The parameters of the command, as an [`MTRWiFiNetworkManagementClusterNetworkPassphraseRequestParams`](../mtrwifinetworkmanagementclusternetworkpassphraserequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRWiFiNetworkManagementClusterNetworkPassphraseResponseParams`](../mtrwifinetworkmanagementclusternetworkpassphraseresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwifinetworkmanagement/networkpassphraserequest(with:completion:))*