# enhancedStepHue(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adjusts the hue of the device with a higher-resolution value.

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
func enhancedStepHue(with params: MTRColorControlClusterEnhancedStepHueParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func enhancedStepHue(with params: MTRColorControlClusterEnhancedStepHueParams) async throws
```

```objc
- (void) enhancedStepHueWithParams:(MTRColorControlClusterEnhancedStepHueParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command changes the hue by a relative step over a transition time.

> **Note**: The enhanced hue is a higher-precision, 16-bit value that provides 256 additional steps between each standard, 8-bit value.

## Parameters

- `params`: An [`MTRColorControlClusterEnhancedStepHueParams`](../mtrcolorcontrolclusterenhancedstephueparams.md) object that contains the command’s parameters, including the step size and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/enhancedstephue(with:completion:))*