# setpointRaiseLower(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Raises or lowers a setpoint by a relative amount.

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
func setpointRaiseLower(with params: MTRThermostatClusterSetpointRaiseLowerParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func setpointRaiseLower(with params: MTRThermostatClusterSetpointRaiseLowerParams) async throws
```

```objc
- (void) setpointRaiseLowerWithParams:(MTRThermostatClusterSetpointRaiseLowerParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command adjusts the heating setpoint, the cooling setpoint, or both, depending on its mode.

## Parameters

- `params`: An [`MTRThermostatClusterSetpointRaiseLowerParams`](../mtrthermostatclustersetpointraiselowerparams.md) object that contains the command’s parameters, including the setpoint mode and the amount of change.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthermostat/setpointraiselower(with:completion:))*