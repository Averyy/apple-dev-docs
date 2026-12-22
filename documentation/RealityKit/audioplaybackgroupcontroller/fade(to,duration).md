# fade(to:duration:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Transitions the gain to the given value over a time interval using a linear curve for all audio resources in the group.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@MainActor
@preconcurrency func fade(to newValue: Audio.Decibel, duration: TimeInterval)
```

## Discussion

The target gain must be zero or negative, where zero is nominal loudness and negative infinity is silent. If the gain is positive, it will be reset to zero.

## Parameters

- `newValue`: The target decibel level.
- `duration`: How long in seconds the fade should last.

## See Also

### Controlling playback
- [func play(at: AVAudioTime) throws](./play%28at%29.md)
  Plays all audio resources in the group asynchronously at a specified time.
- [func seek(to: Duration)](./seek%28to%29.md)
  Sets the playback position to the specified time.
- [func play()](./play%28%29.md)
  Plays the audio resource.
- [func pause()](./pause%28%29.md)
  Pauses playback of the audio resource while maintaining the position in the audio stream.
- [func stop()](./stop%28%29.md)
  Stops playback of the audio resource and discards the location in the audio stream.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackgroupcontroller/fade(to:duration:))*