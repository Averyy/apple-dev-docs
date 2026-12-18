# MTRTimeSynchronizationClusterSetUTCTimeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set UTC Time command in the Time Synchronization cluster, which sets the node’s Coordinated Universal Time (UTC).

**Availability**:
- iOS 17.2+
- iPadOS 17.2+
- Mac Catalyst 17.2+
- macOS 14.2+
- tvOS 17.2+
- visionOS 1.0+
- watchOS 10.2+

## Declaration

```swift
class MTRTimeSynchronizationClusterSetUTCTimeParams
```

```objc
@interface MTRTimeSynchronizationClusterSetUTCTimeParams : NSObject
```

## Topics

### Instance Properties
- [var granularity: NSNumber](./mtrtimesynchronizationclustersetutctimeparams-1ru2r/granularity.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-1ru2r/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timeSource: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-1ru2r/timesource.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtimesynchronizationclustersetutctimeparams-1ru2r/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var utcTime: NSNumber](./mtrtimesynchronizationclustersetutctimeparams-1ru2r/utctime.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTimeSynchronizationClusterSetUtcTimeParams](./mtrtimesynchronizationclustersetutctimeparams-2ms2i.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtimesynchronizationclustersetutctimeparams-1ru2r)*