# PhotogrammetrySession.Result.pointCloud(_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

The result of a request for a point cloud.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 16.0+
- macOS 13.0+

## Declaration

```swift
case pointCloud(PhotogrammetrySession.PointCloud)
```

## Parameters

- `PointCloud`: The created point cloud.

## See Also

### Types of output
- [PhotogrammetrySession.Result.modelFile(_:)](./modelfile%28_%29.md)
  The result of a request for a USDZ file.
- [PhotogrammetrySession.Result.modelEntity(_:)](./modelentity%28_%29.md)
  The result of a request for an in-memory entity.
- [PhotogrammetrySession.Result.bounds(_:)](./bounds%28_%29.md)
  The result of a request for a bounding box.
- [case poses(PhotogrammetrySession.Poses)](./poses%28_%29.md)
  Once initial photogrammetric calculations are complete, a data structure  mapping each sample ID (or index if a folder was used) to the 6DOF algorithmically estimated pose of that sample is returned.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/result/pointcloud(_:))*