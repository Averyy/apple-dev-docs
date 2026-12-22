# distance

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The distance from the ray origin to the hit, or the convex shape travel distance.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
var distance: Float { get }
```

## See Also

### Characterizing the collision cast hit
- [var position: SIMD3<Float>](./position.md)
  The position of the hit.
- [var normal: SIMD3<Float>](./normal.md)
  The normal of the hit.
- [var shapeIndex: Int](./shapeindex.md)
  The index of the shape that was hit.
- [var triangleHit: CollisionCastHit.TriangleHit?](./trianglehit-swift.property.md)
  Information the system provides when a ray touches or intersects a triangle mesh.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisioncasthit/distance)*