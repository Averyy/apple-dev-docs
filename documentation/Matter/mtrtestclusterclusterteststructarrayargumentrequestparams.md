# MTRTestClusterClusterTestStructArrayArgumentRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Test Struct Array Argument Request command in the Unit Testing cluster, which takes several array arguments.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRUnitTestingClusterTestStructArrayArgumentRequestParams

## Declaration

```swift
class MTRTestClusterClusterTestStructArrayArgumentRequestParams
```

```objc
@interface MTRTestClusterClusterTestStructArrayArgumentRequestParams : MTRUnitTestingClusterTestStructArrayArgumentRequestParams
```

## Topics

### Instance Properties
- [var arg1: [Any]](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg1.md)
- [var arg2: [Any]](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg2.md)
- [var arg3: [Any]](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg3.md)
- [var arg4: [Any]](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg4.md)
- [var arg5: NSNumber](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg5.md)
- [var arg6: NSNumber](./mtrtestclusterclusterteststructarrayargumentrequestparams/arg6.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtestclusterclusterteststructarrayargumentrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtestclusterclusterteststructarrayargumentrequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [MTRUnitTestingClusterTestStructArrayArgumentRequestParams](./mtrunittestingclusterteststructarrayargumentrequestparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtestclusterclusterteststructarrayargumentrequestparams)*