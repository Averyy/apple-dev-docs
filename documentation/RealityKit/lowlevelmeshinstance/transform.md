# transform

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The local-to-world transform applied to this mesh instance.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var transform: simd_float4x4 { get set }
```

## See Also

### Positioning instances
- [var instanceTransforms: LowLevelInstanceTransformResource?](./instancetransforms.md)
  The transform buffer for GPU instancing, or `nil` for single-instance rendering.
- [func setInstanceTransforms(LowLevelInstanceTransformResource?) throws(LowLevelRenderContextError)](./setinstancetransforms%28_%29.md)
  Assigns or clears the transform buffer for GPU instancing.
- [var bounds: BoundingSphereBox?](./bounds.md)
  The bounds of this mesh instance, in model space, or `nil` to derive bounds from the mesh part.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshinstance/transform)*