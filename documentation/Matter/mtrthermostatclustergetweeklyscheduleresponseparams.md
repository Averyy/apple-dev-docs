# MTRThermostatClusterGetWeeklyScheduleResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Weekly Schedule command in the Thermostat cluster returns, which carries the requested schedule transitions.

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
class MTRThermostatClusterGetWeeklyScheduleResponseParams
```

```objc
@interface MTRThermostatClusterGetWeeklyScheduleResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrthermostatclustergetweeklyscheduleresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var dayOfWeekForSequence: NSNumber](./mtrthermostatclustergetweeklyscheduleresponseparams/dayofweekforsequence.md)
- [var modeForSequence: NSNumber](./mtrthermostatclustergetweeklyscheduleresponseparams/modeforsequence.md)
- [var numberOfTransitionsForSequence: NSNumber](./mtrthermostatclustergetweeklyscheduleresponseparams/numberoftransitionsforsequence.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrthermostatclustergetweeklyscheduleresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitions: [Any]](./mtrthermostatclustergetweeklyscheduleresponseparams/transitions.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthermostatclustergetweeklyscheduleresponseparams)*