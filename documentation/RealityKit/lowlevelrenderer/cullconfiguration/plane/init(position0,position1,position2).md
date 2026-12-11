# init(position0:position1:position2:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a plane from three positions.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(position0 p0: SIMD3<Float>, position1 p1: SIMD3<Float>, position2 p2: SIMD3<Float>)
```

## Discussion

The plane’s outward normal is computed as `cross(p1 − p0, p2 − p1)`, so the three positions wind counterclockwise when viewed from the outward (culled) side of the plane.

## Parameters

- `p0`: The first position on the plane.
- `p1`: The second position on the plane.
- `p2`: The third position on the plane.

## See Also

### Creating a plane
- [init(position: SIMD3<Float>, direction: SIMD3<Float>)](./init%28position,direction%29.md)
  Creates a plane from a point on the plane and an outward normal direction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/cullconfiguration/plane/init(position0:position1:position2:))*