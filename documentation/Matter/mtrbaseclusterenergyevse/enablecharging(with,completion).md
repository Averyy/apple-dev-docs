# enableCharging(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Enables charging and sets the maximum and minimum charge current.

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
func enableCharging(with params: MTREnergyEVSEClusterEnableChargingParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func enableCharging(with params: MTREnergyEVSEClusterEnableChargingParams) async throws
```

```objc
- (void) enableChargingWithParams:(MTREnergyEVSEClusterEnableChargingParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command enables the electric vehicle supply equipment (EVSE) to charge an electric vehicle (EV).

## Parameters

- `params`: The parameters of the command, as an [`MTREnergyEVSEClusterEnableChargingParams`](../mtrenergyevseclusterenablechargingparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterenergyevse/enablecharging(with:completion:))*