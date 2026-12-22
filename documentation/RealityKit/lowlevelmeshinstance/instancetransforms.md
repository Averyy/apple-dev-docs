# instanceTransforms

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The transform buffer for GPU instancing, or `nil` for single-instance rendering.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var instanceTransforms: LowLevelInstanceTransformResource? { get }
```

## Discussion

When non-`nil`, the renderer issues a single instanced draw call with `instanceTransforms.instanceCount` instances. Each entry is a model-to-local transform; the renderer multiplies it by `transform` to produce the final world transform: `transform * instanceTransforms[i]`.

## See Also

### Positioning instances
- [func setInstanceTransforms(LowLevelInstanceTransformResource?) throws(LowLevelRenderContextError)](./setinstancetransforms%28_%29.md)
  Assigns or clears the transform buffer for GPU instancing.
- [var transform: simd_float4x4](./transform.md)
  The local-to-world transform applied to this mesh instance.
- [var bounds: BoundingSphereBox?](./bounds.md)
  The bounds of this mesh instance, in model space, or `nil` to derive bounds from the mesh part.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshinstance/instancetransforms)*