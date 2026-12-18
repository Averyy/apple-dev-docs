# clearYearDaySchedule(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Clears the specific year day schedule or all year day schedules for the specific user.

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
func clearYearDaySchedule(with params: MTRDoorLockClusterClearYearDayScheduleParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func clearYearDaySchedule(with params: MTRDoorLockClusterClearYearDayScheduleParams) async throws
```

```objc
- (void) clearYearDayScheduleWithParams:(MTRDoorLockClusterClearYearDayScheduleParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterClearYearDayScheduleParams`](../mtrdoorlockclusterclearyeardayscheduleparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/clearyeardayschedule(with:completion:))*