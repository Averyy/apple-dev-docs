# gravity

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

An image’s gravity vector.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
var gravity: CMAcceleration? { get set }
```

## Discussion

Some cameras, including iPhone cameras, capture a gravity vector for each image. This vector indicates the orientation of the camera at the moment you took the picture. RealityKit uses this gravity vector to improve landmark matching with the other images in the session.

## See Also

### Describing the sample
- [let image: CVPixelBuffer](./image.md)
  The image data for this sample.
- [var metadata: [String : Any]](./metadata.md)
  An image’s EXIF metadata.
- [var depthDataMap: CVPixelBuffer?](./depthdatamap.md)
  The image’s depth data.
- [var objectMask: CVPixelBuffer?](./objectmask.md)
  The image’s object mask.
- [var depthConfidenceMap: CVPixelBuffer?](./depthconfidencemap.md)
  Depth confidence map associated with the `depthDataMap` if available. Pixel format is `kCVPixelFormatType_OneComponent8`.
- [var orientation: CGImagePropertyOrientation](./orientation.md)
  The orientation at which the `image` pixel buffer is intended to be displayed in a 2D UI.
- [var boundingBox: simd_float4x4?](./boundingbox.md)
  The bounding box of the scene or object being captured, represented as the transform of a unit cube centered at the origin into an oriented box in the session’s world coordinate system.  The transform can be factored as an SRT into the scale (axis length), orientation (rotation), and center (translation) using `Transform(matrix:)`.
- [PhotogrammetrySample.Camera](./camera-swift.struct.md)
  A read-only data structure representing metadata about the camera used to capture the RGB `image`. All transforms are tagged by the `sessionID` and are only commensurate between samples with the same `sessionID`.
- [var camera: PhotogrammetrySample.Camera?](./camera-swift.property.md)
  Optional information about the camera that captured the image.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysample/gravity)*