# vertexIndex(primitive:vertex:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Returns the vertex index of the specified vertex within the specified primitive.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func vertexIndex(primitive: UInt32, vertex: UInt32) -> UInt32
```

## Return Value

The vertex index of the specified vertex within the specified primitive.

## Parameters

- `primitive`: The zero-based index of the primitive.
- `vertex`: The zero-based index of the vertex within the primitive.

## See Also

### Accessing vertex data
- [var vertexCount: Int](./vertexcount.md)
  The number of vertices in the mesh.
- [var indexCount: Int](./indexcount.md)
  The number of indices in the mesh.
- [func position(at: UInt32) -> SIMD3<Float>](./position%28at%29.md)
  Returns the position of the vertex at the given index.
- [func withPositions<Result>((Span<SIMD3<Float>>) -> Result) -> Result](./withpositions%28_%29.md)
  Provides access to the positions of all the vertices within a callback.
- [func vertexIndex(at: UInt32) -> UInt32](./vertexindex%28at%29.md)
  Returns the vertex index at the given position in the mesh’s flattened primitive index array.
- [func vertices(in: ClothVolumeShape, center: SIMD3<Float>, orientation: simd_quatf) -> [UInt32]](./vertices%28in,center,orientation%29.md)
  Returns the indices of the vertices that lie inside the given volume shape.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothmeshresource/vertexindex(primitive:vertex:))*