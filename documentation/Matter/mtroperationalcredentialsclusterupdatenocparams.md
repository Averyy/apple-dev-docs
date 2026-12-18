# MTROperationalCredentialsClusterUpdateNOCParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Update NOC command in the Operational Credentials cluster, which updates the node operational certificates of a device.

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
class MTROperationalCredentialsClusterUpdateNOCParams
```

```objc
@interface MTROperationalCredentialsClusterUpdateNOCParams : NSObject
```

## Topics

### Instance Properties
- [var icacValue: Data?](./mtroperationalcredentialsclusterupdatenocparams/icacvalue.md)
- [var nocValue: Data](./mtroperationalcredentialsclusterupdatenocparams/nocvalue.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtroperationalcredentialsclusterupdatenocparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtroperationalcredentialsclusterupdatenocparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcredentialsclusterupdatenocparams)*