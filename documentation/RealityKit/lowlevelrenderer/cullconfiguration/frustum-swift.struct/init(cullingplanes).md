# init(cullingPlanes:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a frustum with the given culling planes.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(cullingPlanes: [LowLevelRenderer.CullConfiguration.Plane])
```

## Parameters

- `cullingPlanes`: The planes that define the culling volume.

## See Also

### Creating a frustum
- [init(from: LowLevelRenderer.Camera)](./init%28from%29.md)
  Creates a frustum by computing the culling planes for the given camera.
- [var cullingPlanes: [LowLevelRenderer.CullConfiguration.Plane]](./cullingplanes.md)
  The planes that define the culling volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/cullconfiguration/frustum-swift.struct/init(cullingplanes:))*