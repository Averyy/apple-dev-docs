# MTROperationalCredentialsClusterAddNOCParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Add NOC command in the Operational Credentials cluster, which adds a new node operational certificate to a device.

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
class MTROperationalCredentialsClusterAddNOCParams
```

```objc
@interface MTROperationalCredentialsClusterAddNOCParams : NSObject
```

## Topics

### Instance Properties
- [var adminVendorId: NSNumber](./mtroperationalcredentialsclusteraddnocparams/adminvendorid.md)
- [var caseAdminSubject: NSNumber](./mtroperationalcredentialsclusteraddnocparams/caseadminsubject.md)
- [var icacValue: Data?](./mtroperationalcredentialsclusteraddnocparams/icacvalue.md)
- [var ipkValue: Data](./mtroperationalcredentialsclusteraddnocparams/ipkvalue.md)
- [var nocValue: Data](./mtroperationalcredentialsclusteraddnocparams/nocvalue.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtroperationalcredentialsclusteraddnocparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtroperationalcredentialsclusteraddnocparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcredentialsclusteraddnocparams)*