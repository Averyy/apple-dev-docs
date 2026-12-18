# setActiveScheduleRequestWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the active schedule to the schedule you provide.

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
func setActiveScheduleRequestWith(_ params: MTRThermostatClusterSetActiveScheduleRequestParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func setActiveScheduleRequestWith(_ params: MTRThermostatClusterSetActiveScheduleRequestParams) async throws
```

```objc
- (void) setActiveScheduleRequestWithParams:(MTRThermostatClusterSetActiveScheduleRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRThermostatClusterSetActiveScheduleRequestParams`](../mtrthermostatclustersetactiveschedulerequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthermostat/setactiveschedulerequestwith(_:completion:))*