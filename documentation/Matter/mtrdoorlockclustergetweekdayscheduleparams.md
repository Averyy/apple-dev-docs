# MTRDoorLockClusterGetWeekDayScheduleParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Get Week Day Schedule command in the Door Lock cluster, which retrieves a weekly repeating schedule for a user.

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
class MTRDoorLockClusterGetWeekDayScheduleParams
```

```objc
@interface MTRDoorLockClusterGetWeekDayScheduleParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclustergetweekdayscheduleparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetweekdayscheduleparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustergetweekdayscheduleparams/userindex.md)
- [var weekDayIndex: NSNumber](./mtrdoorlockclustergetweekdayscheduleparams/weekdayindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetweekdayscheduleparams)*