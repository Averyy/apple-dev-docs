# moveToColorTemperature(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the color temperature of the device.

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
func moveToColorTemperature(with params: MTRColorControlClusterMoveToColorTemperatureParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveToColorTemperature(with params: MTRColorControlClusterMoveToColorTemperatureParams) async throws
```

```objc
- (void) moveToColorTemperatureWithParams:(MTRColorControlClusterMoveToColorTemperatureParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the color temperature to a target value over a transition time.

## Parameters

- `params`: An [`MTRColorControlClusterMoveToColorTemperatureParams`](../mtrcolorcontrolclustermovetocolortemperatureparams.md) object that contains the command’s parameters, including the target color temperature and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/movetocolortemperature(with:completion:))*