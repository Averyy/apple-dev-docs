# isPlaying

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether playback is currently active.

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
@preconcurrency var isPlaying: Bool { get }
```

## Discussion

You may experience a small delay between when you call the [`play()`](./play%28%29.md) method and when the [`isPlaying`](./isplaying.md) property reports `true`.

## See Also

### Accessing playback state
- [let resourcesAndEntities: [(AudioResource, Entity)]](./resourcesandentities.md)
  The resource and entity tuples that comprise the playback group


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audioplaybackgroupcontroller/isplaying)*