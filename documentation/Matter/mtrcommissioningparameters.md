# MTRCommissioningParameters

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRCommissioningParameters
```

```objc
@interface MTRCommissioningParameters : NSObject
```

## Topics

### Instance Properties
- [var attestationNonce: Data?](./mtrcommissioningparameters/attestationnonce.md)
  The nonce to use when requesting attestation information from the device.
- [var countryCode: String?](./mtrcommissioningparameters/countrycode.md)
  The country code to provide to the device during commissioning.
- [var csrNonce: Data?](./mtrcommissioningparameters/csrnonce-9eaxq.md)
- [var deviceAttestationDelegate: (any MTRDeviceAttestationDelegate)?](./mtrcommissioningparameters/deviceattestationdelegate.md)
  An optional delegate that can be notified upon completion of device attestation.  See documentation for MTRDeviceAttestationDelegate for details.
- [var failSafeExpiryTimeoutSecs: NSNumber?](./mtrcommissioningparameters/failsafeexpirytimeoutsecs.md)
- [var failSafeTimeout: NSNumber?](./mtrcommissioningparameters/failsafetimeout.md)
  The timeout, in seconds, to set for the fail-safe when calling into the deviceAttestationDelegate and waiting for it to respond.
- [var skipCommissioningComplete: Bool](./mtrcommissioningparameters/skipcommissioningcomplete.md)
  Only perform the PASE steps of commissioning. If set to YES, commissioning will be completed by another admin on the network.
- [var threadOperationalDataset: Data?](./mtrcommissioningparameters/threadoperationaldataset.md)
  The Thread operational dataset, if available.
- [var wifiCredentials: Data?](./mtrcommissioningparameters/wificredentials.md)
  The Wi-Fi Credentials.  Allowed to be nil or 0-length data for an open network, as long as wifiSSID is not nil.
- [var wifiSSID: Data?](./mtrcommissioningparameters/wifissid.md)
  The Wi-Fi SSID, if available.
- [var csrNonce: Data?](./mtrcommissioningparameters/csrnonce-8gx94.md)
  The nonce to use when requesting a CSR for the node’s operational certificate.
- [var extraAttributesToRead: [MTRAttributeRequestPath]?](./mtrcommissioningparameters/extraattributestoread.md)
  List of attribute paths to read from the commissionee (in addition to whatever attributes are already read to handle readEndpointInformation being YES, or to handle other commissioning tasks).
- [var forceThreadScan: Bool](./mtrcommissioningparameters/forcethreadscan.md)
  Whether to force a network scan before requesting Thread credentials. The default is NO.
- [var forceWiFiScan: Bool](./mtrcommissioningparameters/forcewifiscan.md)
  Whether to force a network scan before requesting Wi-Fi credentials. The default is NO.
- [var readEndpointInformation: Bool](./mtrcommissioningparameters/readendpointinformation.md)
  Read device type information from all endpoints during commissioning. Defaults to NO.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters)*