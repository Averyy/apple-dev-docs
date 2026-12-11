# stiffness

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The stiffness by which the particle is pulled towards the position.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var stiffness: Float { get set }
```

## Discussion

In the context of a target shape, this gets multiplied by the weight of the target shape. A stiffness of 0 will effectively inactivate the position constraint.

The valid range is [0.0, 1.0], both included. Values outside the valid range are clamped.

## See Also

### Configuring the constraint
- [var position: SIMD3<Float>](./position.md)
  The target position.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothbodycomponent/targetshape/positionconstraint/stiffness)*