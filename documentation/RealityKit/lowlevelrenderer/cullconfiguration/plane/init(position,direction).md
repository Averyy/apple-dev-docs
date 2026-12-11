# init(position:direction:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a plane from a point on the plane and an outward normal direction.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(position: SIMD3<Float>, direction: SIMD3<Float>)
```

## Parameters

- `position`: A point that lies on the plane.
- `direction`: The outward normal direction of the plane.

## See Also

### Creating a plane
- [init(position0: SIMD3<Float>, position1: SIMD3<Float>, position2: SIMD3<Float>)](./init%28position0,position1,position2%29.md)
  Creates a plane from three positions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/cullconfiguration/plane/init(position:direction:))*