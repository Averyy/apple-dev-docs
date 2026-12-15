# PhotogrammetrySample.Camera

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A read-only data structure representing metadata about the camera used to capture the RGB `image`. All transforms are tagged by the `sessionID` and are only commensurate between samples with the same `sessionID`.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+

## Declaration

```swift
struct Camera
```

## Topics

### Instance Properties
- [var calibrationData: AVCameraCalibrationData?](./camera-swift.struct/calibrationdata.md)
  The calibration data (distortion parameters, etc) for this camera if available.
- [var id: UInt32](./camera-swift.struct/id.md)
  Value identifying the capture device within the `sessionID` in case there are more than 1.
- [var intrinsics: simd_float3x3](./camera-swift.struct/intrinsics.md)
  A matrix that converts between the 2D camera plane and the 3D world coordinate space defined by the `sessionID`.
- [var transform: simd_float4x4](./camera-swift.struct/transform.md)
  The 4x4 homogeneous transform matrix consisting of rotation and translation factors that maps the local camera device coordinate system position and orientation into the world coordinate space tagged by  `sessionID`.

## See Also

### Describing the sample
- [let image: CVPixelBuffer](./image.md)
  The image data for this sample.
- [var metadata: [String : Any]](./metadata.md)
  An image’s EXIF metadata.
- [var depthDataMap: CVPixelBuffer?](./depthdatamap.md)
  The image’s depth data.
- [var gravity: CMAcceleration?](./gravity.md)
  An image’s gravity vector.
- [var objectMask: CVPixelBuffer?](./objectmask.md)
  The image’s object mask.
- [var depthConfidenceMap: CVPixelBuffer?](./depthconfidencemap.md)
  Depth confidence map associated with the `depthDataMap` if available. Pixel format is `kCVPixelFormatType_OneComponent8`.
- [var orientation: CGImagePropertyOrientation](./orientation.md)
  The orientation at which the `image` pixel buffer is intended to be displayed in a 2D UI.
- [var boundingBox: simd_float4x4?](./boundingbox.md)
  The bounding box of the scene or object being captured, represented as the transform of a unit cube centered at the origin into an oriented box in the session’s world coordinate system.  The transform can be factored as an SRT into the scale (axis length), orientation (rotation), and center (translation) using `Transform(matrix:)`.
- [var camera: PhotogrammetrySample.Camera?](./camera-swift.property.md)
  Optional information about the camera that captured the image.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysample/camera-swift.struct)*