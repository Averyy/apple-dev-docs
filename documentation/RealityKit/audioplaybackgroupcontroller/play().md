# play()

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Plays the audio resource.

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
@preconcurrency func play()
```

## Discussion

The controller plays from the beginning of the resource, or from the point at which it was paused if you previously called the [`pause()`](./pause%28%29.md) method during playback. The controller ignores calls to [`play()`](./play%28%29.md) when audio is already playing.

## See Also

### Controlling playback
- [func play(at: AVAudioTime) throws](./play%28at%29.md)
  Plays all audio resources in the group asynchronously at a specified time.
- [func seek(to: Duration)](./seek%28to%29.md)
  Sets the playback position to the specified time.
- [func pause()](./pause%28%29.md)
  Pauses playback of the audio resource while maintaining the position in the audio stream.
- [func stop()](./stop%28%29.md)
  Stops playback of the audio resource and discards the location in the audio stream.
- [func fade(to: Audio.Decibel, duration: TimeInterval)](./fade%28to,duration%29.md)
  Transitions the gain to the given value over a time interval using a linear curve for all audio resources in the group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackgroupcontroller/play())*