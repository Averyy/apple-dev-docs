# windForce

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The wind force applied to particles inside the volume.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var windForce: SIMD3<Float>
```

## Discussion

This force depends on the angle between the force direction and the face normals of the cloth body. Full force is applied when the force direction is perpendicular to the face (aligned with the normal), and no force is applied when the force direction is parallel to the face.

## See Also

### Applying forces
- [var constantForce: SIMD3<Float>](./constantforce.md)
  The constant force applied to particles inside the volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothforcevolumecomponent/windforce)*