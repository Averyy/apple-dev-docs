# play(at:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Plays all audio resources in the group asynchronously at a specified time.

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
@preconcurrency func play(at time: AVAudioTime) throws
```

## Discussion

Use this method to schedule playback of the group to a precise time in the future. This method enables sample-accurate timing for the group and synchronization with other audio sources.

Any call to [`play()`](./play%28%29.md) cancels a pending scheduled time and plays audio immediately. Any call to [`play(at:)`](./play%28at%29.md) cancels a pending scheduled time and reschedules to the new time. The controller ignores calls to [`play()`](./play%28%29.md) when audio is already playing.

Audio preparation must complete before the scheduled playback time to maintain precise timing. If preparation is still in progress when the scheduled time arrives, or if the scheduled time is in the past, playback starts immediately, which may result in timing drift. For accurate synchronization, schedule a time sufficiently far in the future.

The [`isPlaying`](./isplaying.md) property becomes `true` immediately after this call returns. Code that checks `isPlaying` to decide whether to trigger another action reads the correct state without racing against the scheduled start time.

To synchronize this group with other audio sources, use the same base time for all scheduled playback calls.

> **Throws**: An error if the controller fails to schedule playback.

## Parameters

- `time`: The `AVAudioTime` at which the group should start playing.

## See Also

### Controlling playback
- [func seek(to: Duration)](./seek%28to%29.md)
  Sets the playback position to the specified time.
- [func play()](./play%28%29.md)
  Plays the audio resource.
- [func pause()](./pause%28%29.md)
  Pauses playback of the audio resource while maintaining the position in the audio stream.
- [func stop()](./stop%28%29.md)
  Stops playback of the audio resource and discards the location in the audio stream.
- [func fade(to: Audio.Decibel, duration: TimeInterval)](./fade%28to,duration%29.md)
  Transitions the gain to the given value over a time interval using a linear curve for all audio resources in the group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackgroupcontroller/play(at:))*