# VideoPlayerComponent.SpatialVideoMode

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

Spatial Videos’s rendering mode.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
enum SpatialVideoMode
```

## Topics

### Enumeration Cases
- [VideoPlayerComponent.SpatialVideoMode.screen](./spatialvideomode-swift.enum/screen.md)
  Video Screen mode - spatial video rending of video as mono/stereo on screen without portal rendering or treatment.
- [VideoPlayerComponent.SpatialVideoMode.spatial](./spatialvideomode-swift.enum/spatial.md)
  Spatial rendering mode - head-pose based treatments in portal or in full immersive mode set by the immersiveViewingMode.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Rendering spatial video
- [var desiredSpatialVideoMode: VideoPlayerComponent.SpatialVideoMode](./desiredspatialvideomode.md)
  The viewer’s selected spatial video rendering mode.
- [var spatialVideoMode: VideoPlayerComponent.SpatialVideoMode](./spatialvideomode-swift.property.md)
  The currently active spatial video rendering mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/videoplayercomponent/spatialvideomode-swift.enum)*