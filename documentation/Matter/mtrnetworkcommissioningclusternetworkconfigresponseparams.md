# MTRNetworkCommissioningClusterNetworkConfigResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that network configuration commands in the Network Commissioning cluster return, which carries a status and network index.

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
class MTRNetworkCommissioningClusterNetworkConfigResponseParams
```

```objc
@interface MTRNetworkCommissioningClusterNetworkConfigResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrnetworkcommissioningclusternetworkconfigresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var debugText: String?](./mtrnetworkcommissioningclusternetworkconfigresponseparams/debugtext.md)
- [var networkIndex: NSNumber?](./mtrnetworkcommissioningclusternetworkconfigresponseparams/networkindex.md)
- [var networkingStatus: NSNumber](./mtrnetworkcommissioningclusternetworkconfigresponseparams/networkingstatus.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrnetworkcommissioningclusternetworkconfigresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrnetworkcommissioningclusternetworkconfigresponseparams)*