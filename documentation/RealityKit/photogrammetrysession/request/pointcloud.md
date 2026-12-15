# PhotogrammetrySession.Request.pointCloud

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

The raw detected points from the pictures with no polygons connecting them.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 16.0+
- macOS 13.0+

## Declaration

```swift
case pointCloud
```

## See Also

### Specifying the output
- [case modelFile(url: URL, detail: PhotogrammetrySession.Request.Detail, geometry: PhotogrammetrySession.Request.Geometry?)](./modelfile%28url,detail,geometry%29.md)
  An object-creation request saved to a USDZ file or a folder (for OBJ output).
- [case modelEntity(detail: PhotogrammetrySession.Request.Detail, geometry: PhotogrammetrySession.Request.Geometry?)](./modelentity%28detail,geometry%29.md)
  An object-creation request stored in-memory for immediate display.
- [PhotogrammetrySession.Request.poses](./poses.md)
  Requests the estimated pose of the camera in each shot (relative to the common estimated coordinate system shared with the `.bounds` request).
- [PhotogrammetrySession.Request.bounds](./bounds.md)
  An object-creation request that returns a box the same size as the created model.
- [PhotogrammetrySession.Request.Detail](./detail.md)
  Supported levels of detail for a request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/request/pointcloud)*