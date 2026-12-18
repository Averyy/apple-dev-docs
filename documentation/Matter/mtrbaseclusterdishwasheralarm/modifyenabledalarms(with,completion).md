# modifyEnabledAlarms(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Enables or suppresses the specified alarms.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func modifyEnabledAlarms(with params: MTRDishwasherAlarmClusterModifyEnabledAlarmsParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func modifyEnabledAlarms(with params: MTRDishwasherAlarmClusterModifyEnabledAlarmsParams) async throws
```

```objc
- (void) modifyEnabledAlarmsWithParams:(MTRDishwasherAlarmClusterModifyEnabledAlarmsParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDishwasherAlarmClusterModifyEnabledAlarmsParams`](../mtrdishwasheralarmclustermodifyenabledalarmsparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdishwasheralarm/modifyenabledalarms(with:completion:))*