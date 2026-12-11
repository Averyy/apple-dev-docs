# computeCullingPlanes(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Computes the culling planes for this camera’s view volume, writing them to an output span.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func computeCullingPlanes(_ outPlanes: inout OutputSpan<LowLevelRenderer.CullConfiguration.Plane>)
```

## Discussion

The planes are outward-facing: each plane’s normal points away from the visible region. The number of planes depends on the projection type:

- Perspective: six planes, or five when the far plane is at infinity (the far plane is omitted).
- Orthographic: always six planes.
- Custom: four to six planes, omitting the near and/or far plane when it is degenerate.

## Parameters

- `outPlanes`: The span that receives the computed planes. Must have room for at least six planes.

## See Also

### Computing culling planes
- [func computeCullingPlanes() -> [LowLevelRenderer.CullConfiguration.Plane]](./computecullingplanes%28%29.md)
  Computes and returns the culling planes for this camera’s view volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/camera/computecullingplanes(_:))*