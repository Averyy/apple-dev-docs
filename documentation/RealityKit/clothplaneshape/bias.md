# bias

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The distance by which the surface of the plane shape is displaced along the direction of its normal.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var bias: Float
```

## Discussion

This can be used to extend a plane collider slightly above its visual counterpart in order to avoid z-fighting.

## See Also

### Configuring the plane
- [var normal: SIMD3<Float>](./normal.md)
  The normal vector determining the orientation of the plane.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothplaneshape/bias)*