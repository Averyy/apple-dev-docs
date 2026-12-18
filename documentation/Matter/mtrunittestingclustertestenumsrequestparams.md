# MTRUnitTestingClusterTestEnumsRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Test Enums Request command in the Unit Testing cluster, which sends a vendor ID and an enumeration value to echo.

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
class MTRUnitTestingClusterTestEnumsRequestParams
```

```objc
@interface MTRUnitTestingClusterTestEnumsRequestParams : NSObject
```

## Topics

### Instance Properties
- [var arg1: NSNumber](./mtrunittestingclustertestenumsrequestparams/arg1.md)
- [var arg2: NSNumber](./mtrunittestingclustertestenumsrequestparams/arg2.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrunittestingclustertestenumsrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrunittestingclustertestenumsrequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTestClusterClusterTestEnumsRequestParams](./mtrtestclusterclustertestenumsrequestparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrunittestingclustertestenumsrequestparams)*