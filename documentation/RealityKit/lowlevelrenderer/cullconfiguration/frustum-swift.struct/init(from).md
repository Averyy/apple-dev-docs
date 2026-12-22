# init(from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a frustum by computing the culling planes for the given camera.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(from camera: LowLevelRenderer.Camera)
```

## Discussion

Produces up to six outward-facing planes corresponding to the camera’s view volume. For perspective cameras with an infinite far plane, the far plane is omitted, yielding five planes.

## Parameters

- `camera`: The camera whose view volume defines the frustum.

## See Also

### Creating a frustum
- [init(cullingPlanes: [LowLevelRenderer.CullConfiguration.Plane])](./init%28cullingplanes%29.md)
  Creates a frustum with the given culling planes.
- [var cullingPlanes: [LowLevelRenderer.CullConfiguration.Plane]](./cullingplanes.md)
  The planes that define the culling volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/cullconfiguration/frustum-swift.struct/init(from:))*