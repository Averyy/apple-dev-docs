# MTRDoorLockClusterGetWeekDayScheduleResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Week Day Schedule command in the Door Lock cluster returns, which carries a user’s weekly repeating schedule.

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
class MTRDoorLockClusterGetWeekDayScheduleResponseParams
```

```objc
@interface MTRDoorLockClusterGetWeekDayScheduleResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustergetweekdayscheduleresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var daysMask: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/daysmask.md)
- [var endHour: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/endhour.md)
- [var endMinute: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/endminute.md)
- [var startHour: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/starthour.md)
- [var startMinute: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/startminute.md)
- [var status: NSNumber](./mtrdoorlockclustergetweekdayscheduleresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetweekdayscheduleresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustergetweekdayscheduleresponseparams/userindex.md)
- [var weekDayIndex: NSNumber](./mtrdoorlockclustergetweekdayscheduleresponseparams/weekdayindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetweekdayscheduleresponseparams)*