# getWeeklySchedule(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests the weekly schedule from a thermostat.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func getWeeklySchedule(with params: MTRThermostatClusterGetWeeklyScheduleParams, completion: @escaping @Sendable (MTRThermostatClusterGetWeeklyScheduleResponseParams?, (any Error)?) -> Void)
```

```swift
func weeklySchedule(with params: MTRThermostatClusterGetWeeklyScheduleParams) async throws -> MTRThermostatClusterGetWeeklyScheduleResponseParams
```

```objc
- (void) getWeeklyScheduleWithParams:(MTRThermostatClusterGetWeeklyScheduleParams *) params completion:(void (^)(MTRThermostatClusterGetWeeklyScheduleResponseParams *data, NSError *error)) completion;
```

## Discussion

The thermostat responds with a `GetWeeklyScheduleResponse` command.

## Parameters

- `params`: An [`MTRThermostatClusterGetWeeklyScheduleParams`](../mtrthermostatclustergetweeklyscheduleparams.md) object that contains the command’s parameters, including the days and modes to return.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRThermostatClusterGetWeeklyScheduleResponseParams`](../mtrthermostatclustergetweeklyscheduleresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthermostat/getweeklyschedule(with:completion:))*