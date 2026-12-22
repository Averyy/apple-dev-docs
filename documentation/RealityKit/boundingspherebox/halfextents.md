# halfExtents

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The half-extents of the optional axis-aligned bounding box.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var halfExtents: SIMD3<Float>? { get set }
```

## Discussion

When non-`nil`, the renderer uses the box for culling. Setting this to a value expands `radius` to circumscribe the box.

## See Also

### Accessing the dimensions
- [var center: SIMD3<Float>](./center.md)
  The center of the bounding volume in model space.
- [var fullExtents: SIMD3<Float>?](./fullextents.md)
  The full extents of the optional axis-aligned bounding box.
- [var radius: Float](./radius.md)
  The bounding sphere radius.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/boundingspherebox/halfextents)*