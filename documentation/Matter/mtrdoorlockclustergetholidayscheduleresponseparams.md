# MTRDoorLockClusterGetHolidayScheduleResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Holiday Schedule command in the Door Lock cluster returns, which carries a holiday schedule’s times and operating mode.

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
class MTRDoorLockClusterGetHolidayScheduleResponseParams
```

```objc
@interface MTRDoorLockClusterGetHolidayScheduleResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustergetholidayscheduleresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var holidayIndex: NSNumber](./mtrdoorlockclustergetholidayscheduleresponseparams/holidayindex.md)
- [var localEndTime: NSNumber?](./mtrdoorlockclustergetholidayscheduleresponseparams/localendtime.md)
- [var localStartTime: NSNumber?](./mtrdoorlockclustergetholidayscheduleresponseparams/localstarttime.md)
- [var operatingMode: NSNumber?](./mtrdoorlockclustergetholidayscheduleresponseparams/operatingmode.md)
- [var status: NSNumber](./mtrdoorlockclustergetholidayscheduleresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetholidayscheduleresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetholidayscheduleresponseparams)*