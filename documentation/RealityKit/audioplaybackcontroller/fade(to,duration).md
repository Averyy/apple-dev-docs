# fade(to:duration:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Transitions the gain to the given value over a time interval using a linear curve.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency func fade(to newValue: AudioPlaybackController.Decibel, duration: TimeInterval)
```

## Discussion

The target gain must be zero or negative, where zero is nominal loudness and negative infinity is silent. If the gain is positive, it will be reset to zero.

## Parameters

- `newValue`: The target decibel level.
- `duration`: How long in seconds the fade should last.

## See Also

### Setting the volume
- [var gain: AudioPlaybackController.Decibel](./gain.md)
  The individual gain in decibels of the audio playback controller output.
- [AudioPlaybackController.Decibel](./decibel.md)
  The unit for measuring intensity of sound on a logarithmic scale.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackcontroller/fade(to:duration:))*