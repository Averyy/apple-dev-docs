# normal

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The normal vector determining the orientation of the plane.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var normal: SIMD3<Float>
```

## Discussion

Anything on the opposite side of this normal is considered inside the shape.

## See Also

### Configuring the plane
- [var bias: Float](./bias.md)
  The distance by which the surface of the plane shape is displaced along the direction of its normal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothplaneshape/normal)*