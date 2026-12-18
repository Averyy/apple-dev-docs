# moveToHueAndSaturation(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the hue and saturation of the device.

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
func moveToHueAndSaturation(with params: MTRColorControlClusterMoveToHueAndSaturationParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveToHueAndSaturation(with params: MTRColorControlClusterMoveToHueAndSaturationParams) async throws
```

```objc
- (void) moveToHueAndSaturationWithParams:(MTRColorControlClusterMoveToHueAndSaturationParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves both the hue and saturation to target values over a transition time.

## Parameters

- `params`: An [`MTRColorControlClusterMoveToHueAndSaturationParams`](../mtrcolorcontrolclustermovetohueandsaturationparams.md) object that contains the command’s parameters, including the target hue, the target saturation, and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/movetohueandsaturation(with:completion:))*