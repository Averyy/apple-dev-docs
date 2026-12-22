# init(pitch:yaw:roll:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a new transform from the specified Euler angles.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
init(pitch x: Float = 0, yaw y: Float = 0, roll z: Float = 0)
```

## Discussion

The rotation order using intrinsic rotation order is defined as:

1. Rotate around y-axis (yaw). 2. Rotate around the body-fixed x-axis (pitch). 3. Rotate around the body-fixed z-axis (roll).

The rotation order using extrinsic rotation order is defined as:

1. Rotate around the z-axis (roll). 2. Rotate around the world space x-axis (pitch). 3. Rotate around the world space y-axis (yaw).

## Parameters

- `x`: The rotation around the x-axis in radians.
- `y`: The rotation around the y-axis in radians.
- `z`: The rotation around the z-axis in radians.

## See Also

### Creating a transform
- [init()](./init%28%29.md)
  Creates a transform with the values of the identity transform.
- [init(scale: SIMD3<Float>, rotation: simd_quatf, translation: SIMD3<Float>)](./init%28scale,rotation,translation%29.md)
  Creates a new transformation using the given values.
- [init(matrix: float4x4)](./init%28matrix%29.md)
  Creates a new transform represented as a 4x4 matrix.
- [init(AffineTransform3D)](./init%28_%29.md)
- [init(projectiveTransform: ProjectiveTransform3D)](./init%28projectivetransform%29-2mch1.md)
  A convenience initializer for the Transform Component that takes a `ProjectiveTransform3D`
- [init(projectiveTransform: ProjectiveTransform3DFloat)](./init%28projectivetransform%29-6cp20.md)
  A convenience initializer for the Transform Component that takes a `ProjectiveTransform3DFloat`


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/transform/init(pitch:yaw:roll:))*