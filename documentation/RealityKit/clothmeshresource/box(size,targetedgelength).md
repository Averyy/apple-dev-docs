# box(size:targetEdgeLength:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates a box mesh with a topology suitable for cloth simulation.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@MainActor
static func box(size: SIMD3<Float>, targetEdgeLength: Float = defaultTargetEdgeLength) throws -> Self
```

## Return Value

The generated box mesh resource.

## Discussion

- size: The dimensions (width, height, depth) of the generated box, in meters. The resulting box will extend from `-dimensions/2` to `+dimensions/2`.
- targetEdgeLength: The targeted average edge length for the generated mesh, in meters. The generated mesh will contain edges with a length as close as possible to this.

## See Also

### Creating a cloth mesh
- [convenience init(positions: [SIMD3<Float>], triangleIndices: [UInt32]) throws](./init%28positions,triangleindices%29.md)
  Creates a cloth mesh resource from the given vertex positions and triangle indices.
- [convenience init(from: MeshResource) throws](./init%28from%29.md)
  Creates a cloth mesh resource from a rendering mesh resource.
- [static func patch(size: SIMD2<Float>, targetEdgeLength: Float) throws -> Self](./patch%28size,targetedgelength%29.md)
  Creates a rectangular patch mesh with a topology suitable for cloth simulation.
- [static func sphere(radius: Float, targetEdgeLength: Float) throws -> Self](./sphere%28radius,targetedgelength%29.md)
  Creates a sphere mesh with a topology suitable for cloth simulation.
- [static func capsule(height: Float, radius: Float, targetEdgeLength: Float) throws -> Self](./capsule%28height,radius,targetedgelength%29.md)
  Creates a capsule mesh with a topology suitable for cloth simulation.
- [static func cylinder(height: Float, radius: Float, withCaps: Bool, targetEdgeLength: Float) throws -> Self](./cylinder%28height,radius,withcaps,targetedgelength%29.md)
  Creates a cylinder mesh with a topology suitable for cloth simulation.
- [static let defaultTargetEdgeLength: Float](./defaulttargetedgelength.md)
  Default target edge length for mesh generation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothmeshresource/box(size:targetedgelength:))*