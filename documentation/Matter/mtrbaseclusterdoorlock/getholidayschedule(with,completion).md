# getHolidaySchedule(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Gets the holiday schedule at the specified index.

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
func getHolidaySchedule(with params: MTRDoorLockClusterGetHolidayScheduleParams, completion: @escaping @Sendable (MTRDoorLockClusterGetHolidayScheduleResponseParams?, (any Error)?) -> Void)
```

```swift
func holidaySchedule(with params: MTRDoorLockClusterGetHolidayScheduleParams) async throws -> MTRDoorLockClusterGetHolidayScheduleResponseParams
```

```objc
- (void) getHolidayScheduleWithParams:(MTRDoorLockClusterGetHolidayScheduleParams *) params completion:(void (^)(MTRDoorLockClusterGetHolidayScheduleResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterGetHolidayScheduleParams`](../mtrdoorlockclustergetholidayscheduleparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRDoorLockClusterGetHolidayScheduleResponseParams`](../mtrdoorlockclustergetholidayscheduleresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/getholidayschedule(with:completion:))*