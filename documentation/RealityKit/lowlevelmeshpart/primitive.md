# primitive

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The geometric primitive to use when rendering this part.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var primitive: MTLPrimitiveType { get }
```

## Discussion

Corresponds to `MTLPrimitiveType`.

## See Also

### Configuring the geometry
- [var windingOrder: MTLWinding](./windingorder.md)
  The winding order of front-facing polygons.
- [func setIndexRange(indexOffset: Int, indexCount: Int) throws(LowLevelRenderContextError)](./setindexrange%28indexoffset,indexcount%29.md)
  Updates the first index and index count for this mesh part.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshpart/primitive)*