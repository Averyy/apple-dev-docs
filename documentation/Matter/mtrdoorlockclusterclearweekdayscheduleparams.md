# MTRDoorLockClusterClearWeekDayScheduleParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Clear Week Day Schedule command in the Door Lock cluster, which clears one or all of a user’s weekly schedules.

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
class MTRDoorLockClusterClearWeekDayScheduleParams
```

```objc
@interface MTRDoorLockClusterClearWeekDayScheduleParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclusterclearweekdayscheduleparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclusterclearweekdayscheduleparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclusterclearweekdayscheduleparams/userindex.md)
- [var weekDayIndex: NSNumber](./mtrdoorlockclusterclearweekdayscheduleparams/weekdayindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclusterclearweekdayscheduleparams)*