# PhotogrammetrySession.Request.bounds

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

An object-creation request that returns a box the same size as the created model.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
case bounds
```

## Discussion

Use a `bounds` request to quickly retrieve a box the same size as the final created object.

## See Also

### Specifying the output
- [case modelFile(url: URL, detail: PhotogrammetrySession.Request.Detail, geometry: PhotogrammetrySession.Request.Geometry?)](./modelfile%28url,detail,geometry%29.md)
  An object-creation request saved to a USDZ file or a folder (for OBJ output).
- [case modelEntity(detail: PhotogrammetrySession.Request.Detail, geometry: PhotogrammetrySession.Request.Geometry?)](./modelentity%28detail,geometry%29.md)
  An object-creation request stored in-memory for immediate display.
- [PhotogrammetrySession.Request.pointCloud](./pointcloud.md)
  The raw detected points from the pictures with no polygons connecting them.
- [PhotogrammetrySession.Request.poses](./poses.md)
  Requests the estimated pose of the camera in each shot (relative to the common estimated coordinate system shared with the `.bounds` request).
- [PhotogrammetrySession.Request.Detail](./detail.md)
  Supported levels of detail for a request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/request/bounds)*