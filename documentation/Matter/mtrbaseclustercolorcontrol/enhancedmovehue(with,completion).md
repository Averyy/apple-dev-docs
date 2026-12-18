# enhancedMoveHue(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Changes the hue of the device continuously with a higher-resolution value.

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
func enhancedMoveHue(with params: MTRColorControlClusterEnhancedMoveHueParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func enhancedMoveHue(with params: MTRColorControlClusterEnhancedMoveHueParams) async throws
```

```objc
- (void) enhancedMoveHueWithParams:(MTRColorControlClusterEnhancedMoveHueParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command changes the hue at a set rate until it receives a stop command.

> **Note**: The enhanced hue is a higher-precision, 16-bit value that provides 256 additional steps between each standard, 8-bit value.

## Parameters

- `params`: An [`MTRColorControlClusterEnhancedMoveHueParams`](../mtrcolorcontrolclusterenhancedmovehueparams.md) object that contains the command’s parameters, including the move mode that sets the direction and the rate of change.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercolorcontrol/enhancedmovehue(with:completion:))*