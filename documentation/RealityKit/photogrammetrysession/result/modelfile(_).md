# PhotogrammetrySession.Result.modelFile(_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

The result of a request for a USDZ file.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
case modelFile(URL)
```

## Parameters

- `URL`: A file URL pointing to the created USDZ file.

## See Also

### Types of output
- [PhotogrammetrySession.Result.modelEntity(_:)](./modelentity%28_%29.md)
  The result of a request for an in-memory entity.
- [PhotogrammetrySession.Result.bounds(_:)](./bounds%28_%29.md)
  The result of a request for a bounding box.
- [case pointCloud(PhotogrammetrySession.PointCloud)](./pointcloud%28_%29.md)
  The result of a request for a point cloud.
- [case poses(PhotogrammetrySession.Poses)](./poses%28_%29.md)
  Once initial photogrammetric calculations are complete, a data structure  mapping each sample ID (or index if a folder was used) to the 6DOF algorithmically estimated pose of that sample is returned.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/result/modelfile(_:))*