# MTRNetworkCommissioningClusterScanNetworksResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Scan Networks command in the Network Commissioning cluster returns, which carries the networks the device finds.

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
class MTRNetworkCommissioningClusterScanNetworksResponseParams
```

```objc
@interface MTRNetworkCommissioningClusterScanNetworksResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrnetworkcommissioningclusterscannetworksresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var debugText: String?](./mtrnetworkcommissioningclusterscannetworksresponseparams/debugtext.md)
- [var networkingStatus: NSNumber](./mtrnetworkcommissioningclusterscannetworksresponseparams/networkingstatus.md)
- [var threadScanResults: [Any]?](./mtrnetworkcommissioningclusterscannetworksresponseparams/threadscanresults.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrnetworkcommissioningclusterscannetworksresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var wiFiScanResults: [Any]?](./mtrnetworkcommissioningclusterscannetworksresponseparams/wifiscanresults.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrnetworkcommissioningclusterscannetworksresponseparams)*