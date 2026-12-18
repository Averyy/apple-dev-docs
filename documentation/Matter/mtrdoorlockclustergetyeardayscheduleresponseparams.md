# MTRDoorLockClusterGetYearDayScheduleResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Year Day Schedule command in the Door Lock cluster returns, which carries a schedule’s local start and end times.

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
class MTRDoorLockClusterGetYearDayScheduleResponseParams
```

```objc
@interface MTRDoorLockClusterGetYearDayScheduleResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustergetyeardayscheduleresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var localEndTime: NSNumber?](./mtrdoorlockclustergetyeardayscheduleresponseparams/localendtime.md)
- [var localStartTime: NSNumber?](./mtrdoorlockclustergetyeardayscheduleresponseparams/localstarttime.md)
- [var status: NSNumber](./mtrdoorlockclustergetyeardayscheduleresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetyeardayscheduleresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustergetyeardayscheduleresponseparams/userindex.md)
- [var yearDayIndex: NSNumber](./mtrdoorlockclustergetyeardayscheduleresponseparams/yeardayindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetyeardayscheduleresponseparams)*