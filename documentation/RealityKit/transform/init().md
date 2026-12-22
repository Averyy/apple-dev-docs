# init()

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a transform with the values of the identity transform.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
init()
```

## See Also

### Creating a transform
- [init(scale: SIMD3<Float>, rotation: simd_quatf, translation: SIMD3<Float>)](./init%28scale,rotation,translation%29.md)
  Creates a new transformation using the given values.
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

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/transform/init())*