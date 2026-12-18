# clearWeekDaySchedule(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Clears a specific weekly schedule or all weekly schedules for a specific user.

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
func clearWeekDaySchedule(with params: MTRDoorLockClusterClearWeekDayScheduleParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func clearWeekDaySchedule(with params: MTRDoorLockClusterClearWeekDayScheduleParams) async throws
```

```objc
- (void) clearWeekDayScheduleWithParams:(MTRDoorLockClusterClearWeekDayScheduleParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterClearWeekDayScheduleParams`](../mtrdoorlockclusterclearweekdayscheduleparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/clearweekdayschedule(with:completion:))*