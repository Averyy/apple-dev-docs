# MTRTestClusterClusterSimpleStructEchoRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Simple Struct Echo Request command in the Unit Testing cluster, which echoes a structure back.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRUnitTestingClusterSimpleStructEchoRequestParams

## Declaration

```swift
class MTRTestClusterClusterSimpleStructEchoRequestParams
```

```objc
@interface MTRTestClusterClusterSimpleStructEchoRequestParams : MTRUnitTestingClusterSimpleStructEchoRequestParams
```

## Topics

### Instance Properties
- [var arg1: MTRUnitTestingClusterSimpleStruct](./mtrtestclusterclustersimplestructechorequestparams/arg1.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtestclusterclustersimplestructechorequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtestclusterclustersimplestructechorequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [MTRUnitTestingClusterSimpleStructEchoRequestParams](./mtrunittestingclustersimplestructechorequestparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtestclusterclustersimplestructechorequestparams)*