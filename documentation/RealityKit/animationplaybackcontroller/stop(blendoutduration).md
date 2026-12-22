# stop(blendOutDuration:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Stops an animation with a fade-out time.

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
@preconcurrency func stop(blendOutDuration: TimeInterval)
```

## Discussion

This method has no effect if the animation is complete. After you stop the animation, the playback controller becomes invalid. Create a new one with the same resource to play the animation again.

## Parameters

- `blendOutDuration`: Time (in seconds) to fade out the animation before it stops.

## See Also

### Inspecting and controlling playback
- [func pause()](./pause%28%29.md)
  Pauses the animation.
- [func resume()](./resume%28%29.md)
  Resumes a paused animation.
- [func stop()](./stop%28%29.md)
  Stops an animation.
- [var isPlaying: Bool](./isplaying.md)
  A Boolean value that indicates whether the animation plays.
- [var isStopped: Bool](./isstopped.md)
  A Boolean value that indicates whether the animation stopped.
- [var isValid: Bool](./isvalid.md)
  A Boolean value that indicates whether the animation controller is functional.
- [var blendFactor: Float](./blendfactor.md)
  The level of influence the controller gives to its animation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/animationplaybackcontroller/stop(blendoutduration:))*