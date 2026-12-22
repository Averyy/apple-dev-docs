# spatialVideoMode

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The currently active spatial video rendering mode.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
var spatialVideoMode: VideoPlayerComponent.SpatialVideoMode { get }
```

## Discussion

Determined by checking if the current video content is able to satisfy the requested desiredSpatialVideoMode

## See Also

### Rendering spatial video
- [var desiredSpatialVideoMode: VideoPlayerComponent.SpatialVideoMode](./desiredspatialvideomode.md)
  The viewer’s selected spatial video rendering mode.
- [VideoPlayerComponent.SpatialVideoMode](./spatialvideomode-swift.enum.md)
  Spatial Videos’s rendering mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/videoplayercomponent/spatialvideomode-swift.property)*