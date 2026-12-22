# AudioPlaybackController.Decibel

**Framework**: RealityKit  
**Kind**: typealias  
**Role**: Type Alias

The unit for measuring intensity of sound on a logarithmic scale.

**Availability**:
- iOS 13.0+ - Deprecated in 18.0 (renamed: Audio.Decibel)
- iPadOS 13.0+ - Deprecated in 18.0 (renamed: Audio.Decibel)
- Mac Catalyst 13.0+ - Deprecated in 18.0 (renamed: Audio.Decibel)
- macOS 10.15+ - Deprecated in 15.0 (renamed: Audio.Decibel)
- tvOS - Deprecated in 26.0 (renamed: Audio.Decibel)
- visionOS - Deprecated (renamed: Audio.Decibel)

## Declaration

```swift
typealias Decibel = Double
```

## See Also

### Setting the volume
- [var gain: AudioPlaybackController.Decibel](./gain.md)
  The individual gain in decibels of the audio playback controller output.
- [func fade(to: AudioPlaybackController.Decibel, duration: TimeInterval)](./fade%28to,duration%29.md)
  Transitions the gain to the given value over a time interval using a linear curve.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackcontroller/decibel)*