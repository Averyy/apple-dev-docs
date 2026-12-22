# bounds

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The bounding volume of this mesh part, in model space.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var bounds: BoundingSphereBox { get set }
```

## See Also

### Configuring the geometry
- [var primitive: MTLPrimitiveType](./primitive.md)
  The geometric primitive to use when rendering this part.
- [var windingOrder: MTLWinding](./windingorder.md)
  The winding order of front-facing polygons.
- [func setIndexRange(indexOffset: Int, indexCount: Int) throws(LowLevelRenderContextError)](./setindexrange%28indexoffset,indexcount%29.md)
  Updates the first index and index count for this mesh part.
- [var resource: LowLevelMeshResource](./resource.md)
  The mesh resource whose index and vertex buffers this part draws from.
- [var indexOffset: Int](./indexoffset.md)
  The byte offset of the first index.
- [var indexCount: Int](./indexcount.md)
  The number of indices to use for this part.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshpart/bounds)*