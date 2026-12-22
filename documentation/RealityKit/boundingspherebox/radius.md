# radius

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The bounding sphere radius.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var radius: Float { get set }
```

## Discussion

Setting a smaller radius shrinks `halfExtents` to fit within the sphere when necessary.

## See Also

### Accessing the dimensions
- [var center: SIMD3<Float>](./center.md)
  The center of the bounding volume in model space.
- [var halfExtents: SIMD3<Float>?](./halfextents.md)
  The half-extents of the optional axis-aligned bounding box.
- [var fullExtents: SIMD3<Float>?](./fullextents.md)
  The full extents of the optional axis-aligned bounding box.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/boundingspherebox/radius)*