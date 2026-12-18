# MTRTimeSynchronizationClusterSetTimeZoneParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set Time Zone command in the Time Synchronization cluster, which sets the node’s time zone list.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
class MTRTimeSynchronizationClusterSetTimeZoneParams
```

```objc
@interface MTRTimeSynchronizationClusterSetTimeZoneParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrtimesynchronizationclustersettimezoneparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timeZone: [Any]](./mtrtimesynchronizationclustersettimezoneparams/timezone.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtimesynchronizationclustersettimezoneparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtimesynchronizationclustersettimezoneparams)*