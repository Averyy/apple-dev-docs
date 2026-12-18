# MTRTimeSynchronizationClusterSetUtcTimeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set UTC Time command in the Time Synchronization cluster, which sets the node’s Coordinated Universal Time (UTC).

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
class MTRTimeSynchronizationClusterSetUtcTimeParams
```

```objc
@interface MTRTimeSynchronizationClusterSetUtcTimeParams : MTRTimeSynchronizationClusterSetUTCTimeParams
```

## Topics

### Instance Properties
- [var granularity: NSNumber](./mtrtimesynchronizationclustersetutctimeparams-2ms2i/granularity.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-2ms2i/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timeSource: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-2ms2i/timesource.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-2ms2i/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var utcTime: NSNumber](./mtrtimesynchronizationclustersetutctimeparams-2ms2i/utctime.md)

## Relationships

### Inherits From
- [MTRTimeSynchronizationClusterSetUTCTimeParams](./mtrtimesynchronizationclustersetutctimeparams-1ru2r.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtimesynchronizationclustersetutctimeparams-2ms2i)*