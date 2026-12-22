# shapeIndex

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The index of the shape that was hit.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
var shapeIndex: Int { get }
```

## See Also

### Characterizing the collision cast hit
- [var position: SIMD3<Float>](./position.md)
  The position of the hit.
- [var normal: SIMD3<Float>](./normal.md)
  The normal of the hit.
- [var distance: Float](./distance.md)
  The distance from the ray origin to the hit, or the convex shape travel distance.
- [var triangleHit: CollisionCastHit.TriangleHit?](./trianglehit-swift.property.md)
  Information the system provides when a ray touches or intersects a triangle mesh.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisioncasthit/shapeindex)*