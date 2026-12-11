# init(center:fullExtents:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a bounding box with the given center and full extents, with a circumscribed sphere.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(center: SIMD3<Float>, fullExtents: SIMD3<Float>)
```

## Parameters

- `center`: The center of the bounding box in model space.
- `fullExtents`: The full extents of the bounding box along each axis.

## See Also

### Creating a bounding volume
- [init(center: SIMD3<Float>, radius: Float)](./init%28center,radius%29.md)
  Creates a bounding sphere with the given center and radius.
- [init(center: SIMD3<Float>, halfExtents: SIMD3<Float>)](./init%28center,halfextents%29.md)
  Creates a bounding box with the given center and half-extents, with a circumscribed sphere.
- [init(boxMin: SIMD3<Float>, boxMax: SIMD3<Float>)](./init%28boxmin,boxmax%29.md)
  Creates a bounding box from minimum and maximum corner positions, with a circumscribed sphere.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/boundingspherebox/init(center:fullextents:))*