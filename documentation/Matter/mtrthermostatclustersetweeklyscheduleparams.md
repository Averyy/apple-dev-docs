# MTRThermostatClusterSetWeeklyScheduleParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set Weekly Schedule command in the Thermostat cluster, which updates the weekly setpoint schedule.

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
class MTRThermostatClusterSetWeeklyScheduleParams
```

```objc
@interface MTRThermostatClusterSetWeeklyScheduleParams : NSObject
```

## Topics

### Instance Properties
- [var dayOfWeekForSequence: NSNumber](./mtrthermostatclustersetweeklyscheduleparams/dayofweekforsequence.md)
- [var modeForSequence: NSNumber](./mtrthermostatclustersetweeklyscheduleparams/modeforsequence.md)
- [var numberOfTransitionsForSequence: NSNumber](./mtrthermostatclustersetweeklyscheduleparams/numberoftransitionsforsequence.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrthermostatclustersetweeklyscheduleparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrthermostatclustersetweeklyscheduleparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitions: [Any]](./mtrthermostatclustersetweeklyscheduleparams/transitions.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthermostatclustersetweeklyscheduleparams)*