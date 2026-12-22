# seek(to:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Sets the playback position to the specified time.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
@MainActor
@preconcurrency func seek(to time: Duration)
```

## Parameters

- `time`: The desired playback position.

## See Also

### Starting and stopping audio playback
- [func play()](./play%28%29.md)
  Plays the audio resource.
- [func pause()](./pause%28%29.md)
  Pauses playback of the audio resource while maintaining the position in the audio stream.
- [func stop()](./stop%28%29.md)
  Stops playback of the audio resource and discards the location in the audio stream.
- [var isPlaying: Bool](./isplaying.md)
  A Boolean value that indicates whether playback is currently active.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackcontroller/seek(to:))*