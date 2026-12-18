# getYearDaySchedule(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Retrieves the year day schedule for the specified schedule and user indexes.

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
func getYearDaySchedule(with params: MTRDoorLockClusterGetYearDayScheduleParams, completion: @escaping @Sendable (MTRDoorLockClusterGetYearDayScheduleResponseParams?, (any Error)?) -> Void)
```

```swift
func yearDaySchedule(with params: MTRDoorLockClusterGetYearDayScheduleParams) async throws -> MTRDoorLockClusterGetYearDayScheduleResponseParams
```

```objc
- (void) getYearDayScheduleWithParams:(MTRDoorLockClusterGetYearDayScheduleParams *) params completion:(void (^)(MTRDoorLockClusterGetYearDayScheduleResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterGetYearDayScheduleParams`](../mtrdoorlockclustergetyeardayscheduleparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRDoorLockClusterGetYearDayScheduleResponseParams`](../mtrdoorlockclustergetyeardayscheduleresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/getyeardayschedule(with:completion:))*