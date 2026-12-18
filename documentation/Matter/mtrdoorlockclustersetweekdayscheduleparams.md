# MTRDoorLockClusterSetWeekDayScheduleParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set Week Day Schedule command in the Door Lock cluster, which sets a weekly repeating schedule for a user.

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
class MTRDoorLockClusterSetWeekDayScheduleParams
```

```objc
@interface MTRDoorLockClusterSetWeekDayScheduleParams : NSObject
```

## Topics

### Instance Properties
- [var daysMask: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/daysmask.md)
- [var endHour: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/endhour.md)
- [var endMinute: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/endminute.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclustersetweekdayscheduleparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startHour: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/starthour.md)
- [var startMinute: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/startminute.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustersetweekdayscheduleparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/userindex.md)
- [var weekDayIndex: NSNumber](./mtrdoorlockclustersetweekdayscheduleparams/weekdayindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustersetweekdayscheduleparams)*