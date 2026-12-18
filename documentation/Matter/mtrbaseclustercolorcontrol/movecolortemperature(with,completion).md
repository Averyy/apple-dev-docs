# moveColorTemperature(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Changes the color temperature of the device continuously.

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
func moveColorTemperature(with params: MTRColorControlClusterMoveColorTemperatureParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveColorTemperature(with params: MTRColorControlClusterMoveColorTemperatureParams) async throws
```

```objc
- (void) moveColorTemperatureWithParams:(MTRColorControlClusterMoveColorTemperatureParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command changes the color temperature at a set rate until it receives a stop command.

## Parameters

- `params`: An [`MTRColorControlClusterMoveColorTemperatureParams`](../mtrcolorcontrolclustermovecolortemperatureparams.md) object that contains the command’s parameters, including the move mode that sets the direction and the rate of change.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/movecolortemperature(with:completion:))*