# setYearDayScheduleWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets a year day schedule that gives a specified user access between a local start time and a local end time.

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
func setYearDayScheduleWith(_ params: MTRDoorLockClusterSetYearDayScheduleParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func setYearDayScheduleWith(_ params: MTRDoorLockClusterSetYearDayScheduleParams) async throws
```

```objc
- (void) setYearDayScheduleWithParams:(MTRDoorLockClusterSetYearDayScheduleParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDoorLockClusterSetYearDayScheduleParams`](../mtrdoorlockclustersetyeardayscheduleparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdoorlock/setyeardayschedulewith(_:completion:))*