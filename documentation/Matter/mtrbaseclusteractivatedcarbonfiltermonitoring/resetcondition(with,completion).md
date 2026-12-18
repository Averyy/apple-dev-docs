# resetCondition(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Resets the filter condition and change indicator to full resource availability.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func resetCondition(with params: MTRActivatedCarbonFilterMonitoringClusterResetConditionParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func resetCondition(with params: MTRActivatedCarbonFilterMonitoringClusterResetConditionParams?) async throws
```

```objc
- (void) resetConditionWithParams:(MTRActivatedCarbonFilterMonitoringClusterResetConditionParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The device resets the `Condition` and `ChangeIndication` attributes, indicating full resource availability and readiness for use, as initially configured.

## Parameters

- `params`: The parameters of the command, as an [`MTRActivatedCarbonFilterMonitoringClusterResetConditionParams`](../mtractivatedcarbonfiltermonitoringclusterresetconditionparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteractivatedcarbonfiltermonitoring/resetcondition(with:completion:))*