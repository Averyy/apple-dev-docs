# PhotogrammetrySession.Result.poses(_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

Once initial photogrammetric calculations are complete, a data structure  mapping each sample ID (or index if a folder was used) to the 6DOF algorithmically estimated pose of that sample is returned.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+

## Declaration

```swift
case poses(PhotogrammetrySession.Poses)
```

## See Also

### Types of output
- [PhotogrammetrySession.Result.modelFile(_:)](./modelfile%28_%29.md)
  The result of a request for a USDZ file.
- [PhotogrammetrySession.Result.modelEntity(_:)](./modelentity%28_%29.md)
  The result of a request for an in-memory entity.
- [PhotogrammetrySession.Result.bounds(_:)](./bounds%28_%29.md)
  The result of a request for a bounding box.
- [case pointCloud(PhotogrammetrySession.PointCloud)](./pointcloud%28_%29.md)
  The result of a request for a point cloud.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/result/poses(_:))*