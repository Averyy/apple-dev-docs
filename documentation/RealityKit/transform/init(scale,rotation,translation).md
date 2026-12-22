# init(scale:rotation:translation:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a new transformation using the given values.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
init(scale: SIMD3<Float> = SIMD3<Float>(x: 1, y: 1, z: 1), rotation: simd_quatf = simd_quaternion(0, 0, 0, 1), translation: SIMD3<Float> = SIMD3<Float>(x: 0, y: 0, z: 0))
```

## Parameters

- `scale`: A scale factor.
- `rotation`: The rotation given as a unit quaternion.
- `translation`: The translation, or position along the x, y, and z axes.

## See Also

### Creating a transform
- [init()](./init%28%29.md)
  Creates a transform with the values of the identity transform.
- [init(pitch: Float, yaw: Float, roll: Float)](./init%28pitch,yaw,roll%29.md)
  Creates a new transform from the specified Euler angles.
- [init(matrix: float4x4)](./init%28matrix%29.md)
  Creates a new transform represented as a 4x4 matrix.
- [init(AffineTransform3D)](./init%28_%29.md)
- [init(projectiveTransform: ProjectiveTransform3D)](./init%28projectivetransform%29-2mch1.md)
  A convenience initializer for the Transform Component that takes a `ProjectiveTransform3D`
- [init(projectiveTransform: ProjectiveTransform3DFloat)](./init%28projectivetransform%29-6cp20.md)
  A convenience initializer for the Transform Component that takes a `ProjectiveTransform3DFloat`


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/transform/init(scale:rotation:translation:))*