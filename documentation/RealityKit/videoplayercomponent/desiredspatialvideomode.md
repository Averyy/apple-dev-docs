# desiredSpatialVideoMode

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The viewer’s selected spatial video rendering mode.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
var desiredSpatialVideoMode: VideoPlayerComponent.SpatialVideoMode { get set }
```

## Discussion

This is the desired spatial video rendering mode that will be attempted if the content is able to support the requested mode. If the content is not spatial video then the rendering of the video will default back to screen.

## See Also

### Rendering spatial video
- [var spatialVideoMode: VideoPlayerComponent.SpatialVideoMode](./spatialvideomode-swift.property.md)
  The currently active spatial video rendering mode.
- [VideoPlayerComponent.SpatialVideoMode](./spatialvideomode-swift.enum.md)
  Spatial Videos’s rendering mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/videoplayercomponent/desiredspatialvideomode)*